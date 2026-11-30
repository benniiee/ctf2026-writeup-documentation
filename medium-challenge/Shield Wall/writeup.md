# Shield Wall

## Understanding the challenge

The challenge tells us to get into the vault with the role of a commander and retrieve the flag. There are a few obstacles, though. Recruits receive a signed payload, and the signature is a server-side value, so brute-forcing or sniffing around will not help.

The useful information comes from the hints. After clicking **Enter as Recruit**, we can see an assigned session, the payload, and the signature. The second hint asks what the server will return if our session does not have a signature.

My plan was:

- We need to have the role of a commander
- Find out the response of the server by removing the signature in the session in the role of a commander

## Result

After trying it out, I was able to get the flag.

## Additional screenshots

These screenshots are included for reference while following the process described above.

![Image](image.png)

![Image2](image2.png)

![Image3](image3.png)

![Image4](image4.png)

![Image5](image5.png)

![Image6](image6.png)

![Image7](image7.png)
