# Deploy to Hugging Face Spaces (free, HTTPS, 16 GB RAM)

1. Create account at https://huggingface.co -> New Space -> SDK: **Docker** -> Blank -> Public.
2. Push this folder (without venv):
   ```bash
   git init && git add . && git commit -m "deploy"
   git remote add space https://huggingface.co/spaces/<USERNAME>/<SPACE_NAME>
   git push space HEAD:main --force
   ```
   (Use a Hugging Face *write token* as the password.)
3. Wait for the build (~5 min). Live URL: `https://<USERNAME>-<SPACE_NAME>.hf.space`
4. Open it, allow the camera, or use the "Posture Preset Demo" dropdown.

Alternative: Render.com -> New Web Service -> connect GitHub repo -> Runtime Docker (use paid "Starter" plan; free 512 MB is too small for MediaPipe).

Optional env vars: DEVICE_KEY (note: the frontend JS currently sends the default key).
