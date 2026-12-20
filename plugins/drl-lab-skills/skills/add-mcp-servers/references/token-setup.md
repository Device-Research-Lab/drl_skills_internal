# Permanent DRL_MCP_TOKEN setup

Follow only your OS section. Paste the shared reader token at the hidden prompt. Restart your client and check `/mcp` after setup.

## macOS · Keychain and automatic login

1. Run this in Terminal to save the token in Keychain.

~~~zsh
/usr/bin/security add-generic-password -U -a "$USER" -s DRL_MCP_TOKEN -w
~~~

2. Paste this block into Terminal to create and run a login script. It makes the token available to newly launched apps in your login session, including ChatGPT.

~~~zsh
mkdir -p "$HOME/DRL"
cat > "$HOME/DRL/load-token.command" <<'EOF_SCRIPT'
#!/bin/zsh
token=$(/usr/bin/security find-generic-password -a "$USER" -s DRL_MCP_TOKEN -w) || exit 1
[[ -n "$token" ]] && /bin/launchctl setenv DRL_MCP_TOKEN "$token"
EOF_SCRIPT
chmod 700 "$HOME/DRL/load-token.command"
"$HOME/DRL/load-token.command"
~~~

3. In **System Settings → General → Login Items & Extensions → Open at Login**, click **+** and select `DRL/load-token.command` in your home folder. Fully quit and reopen ChatGPT or Terminal.

## Windows · PowerShell

1. Run this once in PowerShell. It saves the token [encrypted for your Windows account](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/convertfrom-securestring).

~~~powershell
Read-Host 'DRL token' -AsSecureString | ConvertFrom-SecureString | Set-Content -Encoding ASCII "$env:LOCALAPPDATA\DRL_MCP_TOKEN.dpapi"
if (!(Test-Path $PROFILE)) { New-Item -ItemType File -Path $PROFILE -Force | Out-Null }
notepad $PROFILE
~~~

2. Append this line in Notepad and save. Open a new PowerShell window and launch Codex or Claude Code there.

~~~powershell
$env:DRL_MCP_TOKEN = [System.Net.NetworkCredential]::new('', (Get-Content "$env:LOCALAPPDATA\DRL_MCP_TOKEN.dpapi" | ConvertTo-SecureString)).Password
~~~

## Linux · Bash and login keyring

1. With an unlocked login keyring, run this in Bash. Install `libsecret-tools` on Ubuntu or Debian if `secret-tool` is missing.

~~~bash
secret-tool store --label='DRL MCP reader' service DRL_MCP_TOKEN account "$USER"
~~~

2. Run this once, then open a new Bash terminal and launch Codex or Claude Code there.

~~~bash
echo 'export DRL_MCP_TOKEN="$(secret-tool lookup service DRL_MCP_TOKEN account "$USER")"' >> ~/.bashrc
~~~
