## Week1 Setup 
I have received an error that had kept saying,

Enter passphrase for key '/home/edwardmiao/.ssh/id_ed25519':

I had asked Gemini how to resolve this problem, and this is what it told me to use:

eval "$(ssh-agent -s)"
ssh-add ~/.ssh/edward