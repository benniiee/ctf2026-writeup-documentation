# Phalanx Cipher

This challenge is now focused on a cipher strategy to get the original content of this message which is in hexadecimal form, and a short repeating xor key means that we need to find, now typically this phase here
will be time consuming, but due to the instruction giving us a hint that the first three hexadecimal is
"U7{", this has accelerated our progress much faster and quicker into now starting deciphering
the rest of the string

In order for me to understand how does this XOR ciphering mechanism work, i did a little bit of digging and understood this (with some AI assistance),

1. We need the length of the XOR key to decipher this (we were given from the instruction already) 
2. We need to use this on the repeating XOR pattern to decipher (the three bytes from the 'U7{')
3. Decrypt the whole string to get the flag

![Image2](image2.png)
 we need to do this in order
"To Hex" (we get the bytes output '55 37 7b') -> 
"From Hex" (we get the 'c9 35 00' output) -> 
"XOR" (we use the 'c9 35 00' as our key for deciphering) ->
"To Hex" once again we convert it into hexadecimal so that we get the byte for the "repeating key"

4. Now we have the long process completed, we will apply this key into the XOR, but this time the whole string,
so we will need to convert it using "From Hex" and lastly the "XOR" with the inputted key

![Image3](image3.png)

and we get our flag (from hexadecimal -> binary bytes -> xor decipher)

## Additional screenshots

These screenshots are included for reference while following the process described above.

![Image](image.png)
