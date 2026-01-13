"""
INFRA ARTIFACT BUILDER
---------------------
Generates non-executable project artifacts based on
an approved BuildPlan.

Rules:
- Writes ONLY to app/output/
- No system commands
- No deployment logic
- Artifacts are human-reviewable
"""

import os
from typing import List
from models import BuildPlan


class ArtifactBuilder:
    """
    Responsible for generating folders and documentation
    from an approved BuildPlan.
    """

    def __init__(self, output_root: str = "output"):
        self.output_root = output_root

    def generate_scaffold(self, plan, source_dir: str):
        """
        Generates a non-executable project scaffold based on page_map.txt.
        This does NOT generate real code. Placeholders only.
        """

        scaffold_root = os.path.join(source_dir, "scaffold")

        # Core folders
        pages_dir = os.path.join(scaffold_root, "pages")
        assets_dir = os.path.join(scaffold_root, "assets")
        css_dir = os.path.join(assets_dir, "css")
        images_dir = os.path.join(assets_dir, "images")
        notes_dir = os.path.join(scaffold_root, "notes")

        for d in [pages_dir, css_dir, images_dir, notes_dir]:
            os.makedirs(d, exist_ok=True)

        # Create page stubs
        for page in plan.pages:
            filename = "index.html" if page.lower() == "home" else f"{page.lower()}.html"
            path = os.path.join(pages_dir, filename)
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"<!-- {page} page placeholder -->\n")

        # CSS placeholder
        with open(os.path.join(css_dir, "styles.css"), "w", encoding="utf-8") as f:
            f.write("/* Corporate clean styles placeholder */\n")

        # Scaffold README
        with open(os.path.join(scaffold_root, "README.md"), "w", encoding="utf-8") as f:
            f.write(
                "SCAFFOLD OVERVIEW\n\n"
                "This folder represents a build-ready skeleton derived from an approved INFRA artifact.\n"
                "Files are placeholders only. No production code has been generated.\n"
            )

        # Layout intent notes
        with open(os.path.join(notes_dir, "layout_intent.md"), "w", encoding="utf-8") as f:
            f.write(
                "# Layout Intent\n\n"
                "Derived from design_notes.txt\n\n"
                "- Hero CTA above the fold\n"
                "- Social proof immediately below hero\n"
                "- Corporate clean spacing and typography\n"
            )

    def generate_pattern_notes(self, source_dir: str):
        """
        Generates architecture-level pattern playbooks inside scaffold/notes.
        Review-only. No production code.
        """

        notes_dir = os.path.join(source_dir, "scaffold", "notes")
        os.makedirs(notes_dir, exist_ok=True)

        patterns = {
            "pattern_hero_cta.md": (
                "# Pattern: Hero CTA\n\n"
                "## Purpose\n"
                "Establish immediate clarity and drive a single primary action above the fold.\n\n"
                "## Structure\n"
                "- Headline: One clear value proposition\n"
                "- Subheadline: Who it’s for + outcome\n"
                "- Primary CTA: One action only\n\n"
                "## Rules\n"
                "- No jargon\n"
                "- No multiple CTAs\n"
                "- CTA visible without scrolling\n\n"
                "## Common Mistakes\n"
                "- Vague headlines\n"
                "- Too many buttons\n"
                "- Talking about features instead of outcomes\n"
            ),

            "pattern_social_proof.md": (
                "# Pattern: Social Proof\n\n"
                "## Purpose\n"
                "Reduce hesitation by demonstrating real-world legitimacy.\n\n"
                "## Acceptable Proof (Early Stage)\n"
                "- Client quotes\n"
                "- Screenshots of work\n"
                "- Logos of tools used\n"
                "- Process transparency\n\n"
                "## Placement\n"
                "- Immediately after hero section\n\n"
                "## Rules\n"
                "- Never exaggerate\n"
                "- Use plain language\n"
                "- Proof must be explainable if questioned\n\n"
                "## What to Avoid\n"
                "- Fake testimonials\n"
                "- Inflated metrics\n"
            ),

            "pattern_corporate_clean.md": (
                "# Pattern: Corporate Clean\n\n"
                "## Purpose\n"
                "Maximize trust with conservative audiences (banks, grants, enterprises).\n\n"
                "## Visual Principles\n"
                "- Generous whitespace\n"
                "- Neutral color palette\n"
                "- Consistent alignment\n\n"
                "## Typography\n"
                "- Clear hierarchy\n"
                "- No novelty fonts\n"
                "- Readability first\n\n"
                "## Why It Works\n"
                "Professional restraint signals reliability and maturity.\n"
            ),
        }

        for filename, content in patterns.items():
            path = os.path.join(notes_dir, filename)
            if not os.path.exists(path):
                with open(path, "w", encoding="utf-8") as f:
                    f.write(content)

    def generate_production_static(self, source_dir: str):
        """
        Generates a deploy-ready static HTML/CSS site from an approved scaffold.
        HARD-GATED. No auto-deploy. Versioned output only.
        """

        # ----- Safety Gate -----
        print("\nPRODUCTION STATIC BUILD — REVIEW")
        pages_dir = os.path.join(source_dir, "scaffold", "pages")
        notes_dir = os.path.join(source_dir, "scaffold", "notes")

        pages = []
        if os.path.isdir(pages_dir):
            for f in os.listdir(pages_dir):
                if f.endswith(".html"):
                    pages.append(f)

        print("Pages to generate:", ", ".join(pages))
        print("Patterns applied: hero_cta, social_proof, corporate_clean")
        print("\nType EXACTLY to proceed:")
        print("CONFIRM PROD BUILD")

        confirm = input(">> ").strip()
        if confirm != "CONFIRM PROD BUILD":
            print("Confirmation failed. Production build aborted.")
            return None

        # ----- Versioned Output Dir -----
        import datetime
        ts = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
        prod_root = os.path.join("output", f"prod_static_v1_{ts}")
        os.makedirs(prod_root, exist_ok=True)

        assets_css = os.path.join(prod_root, "assets", "css")
        assets_img = os.path.join(prod_root, "assets", "images")
        os.makedirs(assets_css, exist_ok=True)
        os.makedirs(assets_img, exist_ok=True)

        # ----- CSS (Corporate Clean) -----
        css_content = (
            "body { font-family: Arial, Helvetica, sans-serif; margin: 0; color: #222; }\n"
            "header { padding: 48px 24px; background: #f5f6f8; }\n"
            "section { padding: 40px 24px; max-width: 1100px; margin: auto; }\n"
            ".cta { display: inline-block; margin-top: 16px; padding: 12px 20px; "
            "background: #1a73e8; color: #fff; text-decoration: none; border-radius: 4px; }\n"
            ".proof { background: #fafafa; border-top: 1px solid #e5e7eb; }\n"
            "footer { padding: 24px; text-align: center; color: #666; }\n"
        )
        with open(os.path.join(assets_css, "styles.css"), "w", encoding="utf-8") as f:
            f.write(css_content)

        # ----- HTML Generator -----
        def page_html(title: str, body: str):
            return (
                "<!doctype html>\n<html lang='en'>\n<head>\n"
                f"<meta charset='utf-8'><title>{title}</title>\n"
                "<meta name='viewport' content='width=device-width, initial-scale=1'>\n"
                "<link rel='stylesheet' href='assets/css/styles.css'>\n"
                "</head>\n<body>\n"
                f"{body}\n"
                "<footer>© Your Company — All rights reserved.</footer>\n"
                "</body></html>\n"
            )

        # ----- Content Sections -----
        hero = (
            "<header><h1>Clear value proposition</h1>"
            "<p>Who this is for and the outcome you deliver.</p>"
            "<a class='cta' href='#contact'>Get Started</a></header>"
        )
        proof = (
            "<section class='proof'><h2>Trusted & Proven</h2>"
            "<p>Early client feedback, tools used, and transparent process.</p></section>"
        )

        # ----- Write Pages -----
        files_created = []

        for page in pages:
            name = "index.html" if page == "index.html" else page
            title = name.replace(".html", "").capitalize()
            body = hero + proof + f"<section><h2>{title}</h2><p>Content goes here.</p></section>"
            html = page_html(title, body)
            out_path = os.path.join(prod_root, name)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(html)
            files_created.append(name)

        # ----- README -----
        readme = (
            "# Production Static Site\n\n"
            "Generated from approved INFRA scaffold.\n"
            "HTML/CSS only. No deployment performed.\n"
        )
        with open(os.path.join(prod_root, "README.md"), "w", encoding="utf-8") as f:
            f.write(readme)
        files_created.append("README.md")

        print("\nPRODUCTION BUILD COMPLETE")
        print("Location:", prod_root)
        print("Files:", ", ".join(files_created))

        return {
            "project_dir": prod_root,
            "files": files_created,
        }

    # --------------------------------------------------
    # Public API
    # --------------------------------------------------

    def generate(self, plan: BuildPlan):
        project_dir = self._safe_project_dir(plan.project_name)
        self._ensure_dir(project_dir)

        files_created = []

        self._write_readme(project_dir, plan)
        files_created.append("README.md")

        self._write_page_map(project_dir, plan)
        files_created.append("page_map.txt")

        self._write_design_notes(project_dir, plan)
        files_created.append("design_notes.txt")

        return {
            "project_dir": project_dir,
            "files": files_created
        }

    # --------------------------------------------------
    # Internal Helpers
    # --------------------------------------------------

    def _safe_project_dir(self, name: str) -> str:
        import datetime

        safe_name = name.lower().replace(" ", "_")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")

        base_path = os.path.join(self.output_root, safe_name)
        version = 1

        while True:
            candidate = f"{base_path}_v{version}_{timestamp}"
            if not os.path.exists(candidate):
                return candidate
            version += 1

    def _ensure_dir(self, path: str):
        os.makedirs(path, exist_ok=True)

    def _write_readme(self, project_dir: str, plan: BuildPlan):
        content = f"""# {plan.project_name}

## Overview
This project scaffold was generated by INFRA as a **review-only artifact**.
No deployment or execution has occurred.

## Site Type
{plan.site_type}

## Stack
{plan.stack_profile}

## Design System
{plan.design_system}

## Pages
{", ".join(plan.pages)}

## Rationale
{plan.notes}

## Governance
- Human-in-the-loop required
- Explicit confirmation needed before any build
"""
        self._write_file(project_dir, "README.md", content)

    def _write_page_map(self, project_dir: str, plan: BuildPlan):
        content = "PAGE MAP\n\n"
        for page in plan.pages:
            content += f"- {page}\n"

        self._write_file(project_dir, "page_map.txt", content)

    def _write_design_notes(self, project_dir: str, plan: BuildPlan):
        content = "DESIGN NOTES\n\n"
        content += f"Design System: {plan.design_system}\n\n"
        content += "Recommended Patterns:\n"

        for pattern in plan.recommended_patterns:
            content += f"\n• {pattern.pattern_id}\n"
            content += f"  - Why: {pattern.rationale}\n"
            content += f"  - Strengths: {', '.join(pattern.strengths)}\n"
            content += f"  - Risks: {', '.join(pattern.risks)}\n"
            content += f"  - Alternatives: {', '.join(pattern.alternatives)}\n"

        self._write_file(project_dir, "design_notes.txt", content)

    def _write_file(self, directory: str, filename: str, content: str):
        path = os.path.join(directory, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
