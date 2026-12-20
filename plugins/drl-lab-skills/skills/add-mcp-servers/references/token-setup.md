# Set DRL_MCP_TOKEN for Codex and Claude Code

Choose one setup below on the machine running the client. Use the shared **reader** token from the lab's approved secret manager. It grants access to all participating servers. Never use the Cloudflare API token. Enter the value only at a hidden local prompt with shell tracing disabled. Keep the variable name in the MCP configuration.

For a single session, start the CLI from that same terminal. For repeat use, store the token encrypted and use a launcher that retrieves it on demand. The client and its child processes can read the environment value. Avoid plaintext secrets in startup files, Windows user variables, project settings and synced dotfiles.

## macOS

### One terminal session (zsh)

Run the block, paste at the prompt and press Return. Start Codex or Claude Code from this window.

~~~zsh
if read -rs 'drl_value?DRL reader token: ' && [[ -n "$drl_value" ]]; then
  export DRL_MCP_TOKEN="$drl_value"
fi
unset drl_value
printf '\n'
~~~

### Persistent Keychain setup

Save the token once in the default keychain. Run this command in Terminal yourself. Keep `-w` last so macOS prompts for the value. Repeat to rotate the saved credential.

~~~zsh
/usr/bin/security add-generic-password -U -a "$USER" -s DRL_MCP_TOKEN -w
~~~

For CLI use, add this function once to `~/.zshrc` and open a new terminal. Run `drl_client codex` or `drl_client claude` each time. Registration with the MCP CLI is a separate one-time step.

~~~zsh
drl_client() (
  case "$1" in codex|claude) ;; *) return 2 ;; esac
  DRL_MCP_TOKEN=$(/usr/bin/security find-generic-password -a "$USER" -s DRL_MCP_TOKEN -w) || return 1
  [[ -n "$DRL_MCP_TOKEN" ]] || return 1
  export DRL_MCP_TOKEN
  "$@"
)
~~~

### ChatGPT desktop from the Dock

A Dock launch does not read `~/.zshrc`. If you accept making the token available to **all future apps launched in your login context**, run the following once per login after saving it in Keychain. This passes the value briefly as a process argument. Prefer the CLI launcher on shared systems.

~~~zsh
#!/bin/zsh
if drl_value=$(/usr/bin/security find-generic-password -a "$USER" -s DRL_MCP_TOKEN -w) && [[ -n "$drl_value" ]]; then
  /bin/launchctl setenv DRL_MCP_TOKEN "$drl_value"
fi
unset drl_value
~~~

For automatic setup, save that entire block including the first line as plain text in `~/DRL-login.command`, run `chmod 700 ~/DRL-login.command`, then add the file under **System Settings → General → Login Items & Extensions → Open at Login**. A Terminal window may appear and Keychain may ask for approval. Fully quit and reopen ChatGPT after the script finishes, including after rotation. If the app starts first, restart it.

Check the login environment without showing the secret with `test -n "$(/bin/launchctl getenv DRL_MCP_TOKEN)" && echo Available || echo Missing`. To undo, remove the login item, run `launchctl unsetenv DRL_MCP_TOKEN` and quit affected apps. Remove the Keychain item through Keychain Access when no longer needed.

See [Apple’s environment guide](https://support.apple.com/guide/terminal/use-environment-variables-apd382cc5fa-4f58-4449-b20a-41c53c006f8f/mac) and the local manuals `man security` and `man launchctl`.

## Windows (PowerShell)

### One terminal session

~~~powershell
$secret = Read-Host 'DRL reader token' -AsSecureString
if ($secret.Length -gt 0) {
    $env:DRL_MCP_TOKEN = [System.Net.NetworkCredential]::new('', $secret).Password
}
Remove-Variable secret
~~~

### Persistent encrypted setup

Run once in Windows PowerShell or PowerShell 7 under your own account. This saves an encrypted file using [Windows DPAPI](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/convertfrom-securestring). Repeat to rotate it. Use the same Windows user and machine.

~~~powershell
$secret = Read-Host 'DRL reader token' -AsSecureString
if ($secret.Length -gt 0) {
    $secret | ConvertFrom-SecureString | Set-Content -Encoding ASCII -LiteralPath "$env:LOCALAPPDATA\DRL_MCP_TOKEN.dpapi"
}
Remove-Variable secret
~~~

Save the function below in your PowerShell profile (`$PROFILE`, create the file if missing) and open a fresh shell. Run `Start-DrlClient codex` or `Start-DrlClient claude`. For a desktop app, fully exit it first and pass the quoted full path to the trusted executable instead. A Start menu launch bypasses this function. Follow managed profile policies.

~~~powershell
function Start-DrlClient([string]$Client) {
    $previous = $env:DRL_MCP_TOKEN
    try {
        $secret = Get-Content -LiteralPath "$env:LOCALAPPDATA\DRL_MCP_TOKEN.dpapi" -ErrorAction Stop |
            ConvertTo-SecureString -ErrorAction Stop
        if (!$secret -or !$secret.Length) { throw 'Missing DRL token' }
        $env:DRL_MCP_TOKEN = [System.Net.NetworkCredential]::new('', $secret).Password
        & $Client
    } finally {
        $env:DRL_MCP_TOKEN = $previous
    }
}
~~~

Check the current shell with `if ($env:DRL_MCP_TOKEN) { 'Available' } else { 'Missing' }`. Clear a temporary value with `Remove-Item Env:DRL_MCP_TOKEN -ErrorAction SilentlyContinue`. For permanent removal delete the DPAPI file and remove the profile function. [PowerShell environment scopes](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)

## Linux (Bash)

### One terminal session

~~~bash
if IFS= read -rs -p 'DRL reader token: ' drl_value && [[ -n "$drl_value" ]]; then
  export DRL_MCP_TOKEN="$drl_value"
fi
unset drl_value
printf '\n'
~~~

### Persistent Secret Service setup

Use [secret-tool](https://manpages.ubuntu.com/manpages/bionic/man1/secret-tool.1.html) with an unlocked persistent login keyring. On Debian/Ubuntu the package is `libsecret-tools`. Run this interactively and paste the token at the hidden password prompt. Repeat with the same attributes for rotation.

~~~bash
secret-tool store --label='DRL MCP reader' service DRL_MCP_TOKEN account "$USER"
~~~

Add the function below to `~/.bashrc` and open a new interactive Bash session. Start with `drl_client codex` or `drl_client claude`. For a trusted GUI client, quit it first and launch its absolute executable path through the function. Desktop shortcuts bypass Bash startup files. On a headless host without a keyring, use the one-session prompt or your approved secret manager's process launcher.

~~~bash
drl_client() (
  DRL_MCP_TOKEN=$(secret-tool lookup service DRL_MCP_TOKEN account "$USER") || return 1
  [[ -n "$DRL_MCP_TOKEN" ]] || return 1
  export DRL_MCP_TOKEN
  "$@"
)
~~~

To remove the saved item use `secret-tool clear service DRL_MCP_TOKEN account "$USER"` and remove the function.

## Verify on every platform

For macOS or Linux a temporary shell export can be checked with `test -n "${DRL_MCP_TOKEN:-}" && echo Available || echo Missing` and cleared with `unset DRL_MCP_TOKEN`. The persistent launchers deliberately leave the parent shell unchanged. A missing variable there is normal.

Return to [Register the wiki](../SKILL.md#register-the-wiki). Start a fresh client using your chosen method. Check `/mcp` and run the skill's read-only search. A presence check alone cannot verify authentication. After rotation update local storage and restart clients. Clearing a local copy does not revoke the shared token on the servers.
