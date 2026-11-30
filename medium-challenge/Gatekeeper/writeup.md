# Gatekeeper

This one instructs me to essentially connect to this machine and read the flag.txt on the directory,
problem is that a filter block is placed to prevent common obvious attacks, so what i found out is that i tried
the typical ";", and as expected it did not worked, but if we try to think it psychologically, what about the commands that are being used legitimately?, the pipe "|" should work, because filtering this will be painstakenly hard and complext, and by doing that  it will break actual commands that are legitimate, so unless they did that, then i should be able to bypass the filter block, trying it actually proved my theory right, and i found the flag.txt in the folder, executing "cat flag.txt" has given me the flag for this challenge

## Additional screenshots

These screenshots are included for reference while following the process described above.

![Image](image.png)

![Image2](image2.png)
