---
name: hermes-tool-troubleshooting
description: Troubleshoot Hermes Agent tool issues, particularly filesystem access problems caused by environment misconfiguration or unexpected SSH connections
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [troubleshooting, hermes, tools, filesystem, ssh, environment]
    related_skills: [systematic-debugging, plan, writing-plans]
---

# Hermes Tool Troubleshooting

## Overview

When Hermes Agent tools fail unexpectedly, especially with SSH/connection errors during filesystem operations, follow this systematic approach to diagnose and resolve the issue.

## Common Symptoms

- Filesystem tools (terminal, read_file, search_files, write_file, etc.) fail with SSH connection errors
- Error messages mentioning specific hosts (e.g., "connect to host [hostname] port 22: Connection timed out")
- Memory operations and non-filesystem tools work normally
- Issue persists across different tool types but affects filesystem access specifically

## When to Use

Use this skill when:
- You get SSH-related errors when trying to access files through Hermes tools
- The error mentions a specific host that you're not intentionally connecting to
- Basic filesystem operations work outside of Hermes (in shell) but fail through tools
- You need to distinguish between environment configuration issues vs. actual connectivity problems

## The Diagnostic Process

### Phase 1: Isolate the Problem

**Step 1: Confirm the scope of the issue**
- Test memory operations: `memory(action='add', target='memory', content='test')`
- Test non-filesystem tools: `execute_code(code='print("test")')`, `honcho_profile()`
- Test filesystem tools: `read_file(path='/etc/hostname', limit=1)`, `terminal(command='pwd')`

**Step 2: Characterize the error**
- Note the exact error message
- Identify which host/port it's trying to connect to
- Note which specific tools fail vs. which work

**Step 3: Test direct filesystem access**
- If you have shell access, test the same paths directly:
  ```bash
  ls -la /path/to/file
  cat /path/to/file | head -5
  ```
- This determines if the issue is with the file itself or with Hermes' access method

### Phase 2: Investigate Environment & Configuration

**Step 4: Check environment variables**
- Look for SSH-related variables: `SSH_CLIENT`, `SSH_TTY`, `SSH_CONNECTION`
- Check for Hermes-specific configuration: `HERMES_*` variables
- Check for proxy or forwarding settings: `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`

**Step 5: Examine Hermes configuration**
- Check `~/.hermes/config.yaml` for tool-specific settings
- Look for filesystem tool configurations or SSH-related settings
- Verify the default working directory and path mappings

**Step 6: Check for forced tool routing**
- Some environments may route filesystem tools through SSH jump hosts or proxies
- Check if there are aliases, scripts, or environment variables forcing SSH usage

### Phase 3: Implement Workarounds & Solutions

**Step 4: Test alternative access methods**
- Try different path representations:
  - WSL: `/mnt/c/Users/...` vs `C:\Users\...`
  - Relative paths from known working directories
  - Symbolic links or mounted paths
- Test if the issue affects all paths or only specific ones

**Step 5: Use working tools to bypass the issue**
- If memory works, use it to store intermediate results
- If execute_code works, use it for processing that doesn't require file access
- Consider copying files to a known-good location first (if partial access works)

**Step 6: Address root configuration issues**
- If SSH keys are missing/misplaced: `ssh-keygen` and configure properly
- If proxy settings are incorrect: unset or correct proxy variables
- If Hermes config is wrong: edit `~/.hermes/config.yaml`
- If environment variables are forcing SSH: unset relevant variables

## Specific Case: Unexpected SSH Connections

When tools try to connect to an unexpected host like `michaels-macbook-pro-3`:

1. **Check for hardcoded hosts**: Search Hermes config and scripts for the hostname
   ```bash
   grep -r "michaels-macbook-pro-3" ~/.hermes/
   ```

2. **Check SSH configuration**: Examine `~/.ssh/config` for Host definitions that might be catching your paths

3. **Check for filesystem tool overrides**: Some Hermes installations may have custom filesystem tools that route through specific hosts

4. **Verify WSL/Windows path handling**: In WSL environments, ensure path conversions aren't triggering unexpected behavior

## Prevention Strategies

- Always test tool access with known-good paths first (like `/etc/hostname` or `~/.bashrc`)
- Keep a baseline of working tool calls in your session notes
- When setting up new environments, test filesystem tools early
- Document working configurations in your Hermes skills/notes

## Verification

After applying fixes, verify with:
```python
# Test basic read
read_file(path='/etc/hostname', limit=1)

# Test basic write (in temp dir)
write_file(path='/tmp/test_hermes.txt', content='test')

# Test directory listing
search_files(pattern='*', path='/tmp', target='files', limit=3)
```

## Escalation

If the issue persists:
1. Check if other users/machines in your environment have the same problem
2. Look for recent changes to Hermes installation or configuration
3. Consider if filesystem tools were recently updated or replaced
4. Check Hermes logs for more detailed error information
5. As a last resort, reinstall or reset Hermes tool configurations

## Related Techniques

- Use `systematic-debugging` for general problem-solving approaches
- Use `plan` and `writing-plans` to document your troubleshooting process
- Consider creating a specific skill for your environment if this is a recurring issue