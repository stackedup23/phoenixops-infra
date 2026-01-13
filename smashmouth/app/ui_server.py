# ============================================================
# 🔥 PhoenixOps DeepSeek-Coder UI Server (Stable Build v2)
# Purpose: Connect Gradio frontend → Ollama DeepSeek-Coder backend
# ============================================================

from consume_handoff import load_handoff
import gradio as gr
import subprocess
import datetime
import os
import tempfile

# ============================================================
# 📁 Target Directory — Where DeepSeek will save output patches
# ============================================================
TARGET_DIR = "/home/felix/phoenixops/site/app"


# ============================================================
# 🧠 Core Logic: Process uploaded code and user instructions
# ============================================================
def process_code(prompt, uploaded_file):
    """
    Smashmouth execution handler.
    - Accepts user prompt + optional source file
    - Enforces handoff + safety constraints
    - Sends controlled instruction to DeepSeek
    - Returns diff-only output
    """

    # ------------------------------------------------------------
    # 🔐 Execution Gate — HARD BLOCK if no approved handoff exists
    # ------------------------------------------------------------
    try:
        handoff = load_handoff()
    except Exception as e:
        return "", f"❌ EXECUTION BLOCKED: {str(e)}", None

    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    file_path = ""
    file_content = ""

    # ------------------------------------------------------------
    # 📂 Step 1: Handle uploaded source file (if present)
    # ------------------------------------------------------------
    if uploaded_file:
        file_path = uploaded_file.name
        with open(file_path, "r") as f:
            file_content = f.read()

        prompt = (
            f"File: {file_path}\n\n"
            f"{file_content}\n\n"
            f"User instruction:\n{prompt}"
        )

    # ------------------------------------------------------------
    # 🧠 Step 2: Enforce DIFF-ONLY + SAFE EXECUTION CONSTRAINTS
    # ------------------------------------------------------------
    prompt = (
        "YOU ARE A CODE EXECUTION ENGINE.\n"
        "OUTPUT A UNIFIED DIFF ONLY.\n"
        "NO EXPLANATIONS. NO MARKDOWN. NO COMMENTS.\n"
        "DO NOT CREATE NEW FILES UNLESS EXPLICITLY INSTRUCTED.\n"
        "DO NOT MODIFY UNRELATED FILES.\n"
        "FOLLOW THE APPROVED DESIGN AND CONSTRAINTS EXACTLY.\n\n"
        + prompt
    )

    # ------------------------------------------------------------
    # 🤖 Step 3: Send prompt to DeepSeek via Ollama CLI
    # ------------------------------------------------------------
    try:
        result = subprocess.run(
            ["/usr/local/bin/ollama", "run", "deepseek-coder"],
            input=prompt,
            text=True,
            capture_output=True,
            timeout=180
        )

        # --------------------------------------------------------
        # 📤 Step 4: Collect model output and logs
        # --------------------------------------------------------
        output = result.stdout.strip()
        logs = result.stderr.strip()

        # --------------------------------------------------------
        # 💾 Step 5: Save model output to timestamped patch file
        # --------------------------------------------------------
        if uploaded_file:
            output_filename = f"deepseek_patch_{timestamp}.txt"
            output_path = os.path.join(TARGET_DIR, output_filename)

            with open(output_path, "w") as f:
                f.write(output)

            return output, logs or f"[{timestamp}] ✅ Patch created", output_path

        return output, logs or f"[{timestamp}] ✅ Execution complete", None

    # ------------------------------------------------------------
    # ⚠️ Step 6: Handle runtime exceptions cleanly
    # ------------------------------------------------------------
    except Exception as e:
        return "", f"[{timestamp}] ❌ Error: {str(e)}", None


# ============================================================
# 🎨 Gradio Interface — PhoenixOps Terminal Theme
# ============================================================
with gr.Blocks(
    theme=gr.themes.Base(primary_hue="orange"),
    css="""
        body {
            background-color: #000;
            font-family: 'JetBrains Mono', monospace;
        }
        .gradio-container {
            background: radial-gradient(circle at top, #1a001a, #000);
            box-shadow: 0 0 25px #a020f0;
        }
        textarea, input {
            background: #111 !important;
            color: #ffcc80 !important;
            border: 1px solid #a020f0 !important;
        }
        h1, .title {
            text-align: center;
            font-size: 2rem;
            color: #ffa500;
            text-shadow: 0 0 20px #ff00ff, 0 0 40px #ffa500;
        }
    """
) as app:
    # ------------------------------------------------------------
    # 🧩 UI Layout
    # ------------------------------------------------------------
    gr.Markdown("# 🔥 PhoenixOps DeepSeek-Coder Terminal v2 🔥")

    # Input + Output Sections
    with gr.Row():
        prompt_box = gr.Textbox(
            label="🧠 Prompt or Instruction",
            placeholder="Enter coding prompt or paste your code...",
            lines=10,
        )
        output_box = gr.Textbox(
            label="💡 Model Output",
            lines=10,
            interactive=False,
        )

    # Logs Console
    logs_box = gr.Textbox(label="📜 Logs / Console", lines=6, interactive=False)

    # Upload File
    file_upload = gr.File(label="📂 Upload Source File (optional)")

    # Buttons
    with gr.Row():
        run_button = gr.Button("⚡ Run Fix", variant="primary")
        clear_button = gr.Button("🧹 Clear All")

    # Download Output File
    download_output = gr.File(label="📥 Download Fixed File")

    # ------------------------------------------------------------
    # 🔗 Functional Bindings
    # ------------------------------------------------------------
    run_button.click(
        fn=process_code,
        inputs=[prompt_box, file_upload],
        outputs=[output_box, logs_box, download_output]
    )

    clear_button.click(
        fn=lambda: ("", "", None),
        inputs=None,
        outputs=[prompt_box, output_box, logs_box, download_output]
    )


# ============================================================
# 🚀 App Launch
# ============================================================
if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        allowed_paths=["/home/felix/phoenixops/site/app"]
    )
