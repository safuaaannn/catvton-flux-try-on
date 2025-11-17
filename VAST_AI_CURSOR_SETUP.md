# Connecting Cursor to Vast.ai Instance

This guide shows you how to connect Cursor IDE to your Vast.ai GPU instance for remote development.

## Your Vast.ai Connection Details

### Direct Connection
```bash
ssh -p 18970 root@64.62.194.202 -L 8080:localhost:8080
```

### Proxy Connection (Alternative)
```bash
ssh -p 14715 root@ssh4.vast.ai -L 8080:localhost:8080
```

## Step 1: Set Up SSH Config (Recommended)

Add this to your `~/.ssh/config` file for easier connection:

```ssh-config
Host vast-ai-direct
    HostName 64.62.194.202
    Port 18970
    User root
    LocalForward 8080 localhost:8080
    ServerAliveInterval 60
    ServerAliveCountMax 3
    IdentityFile ~/.ssh/id_rsa

Host vast-ai-proxy
    HostName ssh4.vast.ai
    Port 14715
    User root
    LocalForward 8080 localhost:8080
    ServerAliveInterval 60
    ServerAliveCountMax 3
    IdentityFile ~/.ssh/id_rsa
```

**To add this:**
```bash
# Edit your SSH config
nano ~/.ssh/config
# or
code ~/.ssh/config
```

Then paste the config above and save.

## Step 2: Connect Cursor to Vast.ai

### Method 1: Using SSH Config (Easiest)

1. **Open Command Palette**: Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)

2. **Connect to Host**: Type `Remote-SSH: Connect to Host...`

3. **Select Host**: Choose either:
   - `vast-ai-direct` (direct connection)
   - `vast-ai-proxy` (proxy connection)

4. **Enter Password**: If prompted, enter your Vast.ai instance password

5. **Open Folder**: After connecting:
   - `File` → `Open Folder...`
   - Navigate to your project: `/root/catvton-flux-try-on` (or wherever you cloned it)

### Method 2: Direct Connection String

1. **Open Command Palette**: `Ctrl+Shift+P`

2. **Connect to Host**: Type `Remote-SSH: Connect to Host...`

3. **Enter Connection String**:
   - Direct: `root@64.62.194.202 -p 18970`
   - Proxy: `root@ssh4.vast.ai -p 14715`

4. **Select Platform**: Choose `Linux`

5. **Enter Password**: Enter your Vast.ai instance password

6. **Open Folder**: Navigate to your project directory

## Step 3: Install Remote Extensions

Cursor will prompt you to install the Remote-SSH extension on the remote server. Click "Install" when prompted.

## Step 4: Verify Connection

Once connected, open a terminal in Cursor (`Ctrl+`` or `View` → `Terminal`) and run:

```bash
hostname
pwd
nvidia-smi  # Check GPU availability
```

## Step 5: Set Up Your Project on Vast.ai

If you haven't already, clone or transfer your project:

```bash
# Option 1: Clone from GitHub (if you've pushed it)
cd /root
git clone https://github.com/YOUR_USERNAME/catvton-flux-try-on.git
cd catvton-flux-try-on

# Option 2: Transfer files using rsync (from local machine)
# Run this from your LOCAL terminal:
rsync -avz -e "ssh -p 18970" \
  /home/pj/Documents/catvton-flux-try-on/ \
  root@64.62.194.202:/root/catvton-flux-try-on/
```

## Port Forwarding

The `-L 8080:localhost:8080` flag forwards port 8080 from the remote to your local machine. This is useful for:
- Web interfaces (Gradio, Jupyter, etc.)
- API endpoints
- Any service running on port 8080

To access a service running on the remote:
- Remote service on port 8080 → Access via `http://localhost:8080` on your local machine

## Troubleshooting

### Connection Issues

1. **Check SSH Key**: Make sure your public key is added to Vast.ai
   ```bash
   cat ~/.ssh/id_rsa.pub
   ```

2. **Test Connection**: Try connecting via terminal first
   ```bash
   ssh -p 18970 root@64.62.194.202
   ```

3. **Check Firewall**: Ensure Vast.ai instance allows SSH connections

### Permission Issues

If you get permission errors:
```bash
# On Vast.ai instance
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

### Connection Drops

Add to `~/.ssh/config`:
```
ServerAliveInterval 60
ServerAliveCountMax 3
```

## Quick Commands

### Connect via Terminal (for quick access)
```bash
# Direct
ssh -p 18970 root@64.62.194.202

# With port forwarding
ssh -p 18970 root@64.62.194.202 -L 8080:localhost:8080

# Proxy
ssh -p 14715 root@ssh4.vast.ai -L 8080:localhost:8080
```

### Transfer Files
```bash
# From local to remote
scp -P 18970 file.txt root@64.62.194.202:/root/

# From remote to local
scp -P 18970 root@64.62.194.202:/root/file.txt ./
```

## Next Steps

Once connected:
1. Install dependencies: `pip install -r requirements.txt`
2. Set up HuggingFace: `huggingface-cli login`
3. Run inference: `python tryon_inference_lora.py ...`

## Notes

- **Direct connection** is usually faster but may be blocked by some networks
- **Proxy connection** works through firewalls but may be slightly slower
- Port forwarding (`-L 8080:localhost:8080`) is optional but useful for web services
- Keep your SSH key secure and never commit it to git


