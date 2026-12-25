# Reflection

## Week 1

### SSH setup

**The problem:** While setting up SSH, I kept seeing this message:

```text
Enter passphrase for key '/home/edwardmiao/.ssh/id_ed25519':
```

**What I tried:** I asked Gemini how to resolve this, and it told me to run these two commands:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/edward
```

**What the commands do:**

- `eval "$(ssh-agent -s)"` starts the SSH agent, a program that remembers unlocked keys, and connects my terminal to it.
- `ssh-add` adds a key to the agent. It asks for the passphrase once, and then the agent supplies the key whenever it is needed.

**What I learned:** The message was not actually an error. My SSH key is protected by a passphrase, and SSH was asking me to unlock it.
