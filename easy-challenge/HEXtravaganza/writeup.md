# HEXtravaganza

This one was particularly something i never seen before and never experienced, so it says that the zip file has a password even though it never was added by the owner, the readme.txt is fine to open but the flag.txt is not,

So reading the readme.txt gives me two base64 like format strings

![Image](image.png)

Now i was confused as to why the other string was not decoded properly, after looking into it a bit, it is
formatted into a way that is like the caesar cipher, so i searched in the cyberChef tools as to what is the caesar cipher, which led me to ROT 13 and deciphering it with the default number (13, 

![Image2](image2.png)

).

With the deciphered text, it gives me a very big hint, regarding zip file?, so it says something about
the faivorite number being 08, but the zip file hex having two 09's, so my first assumption is (mistakenly) to bruteforce this because i was trying to multitask on the other challenges due to one day being late, but after
reading it properly, i remembered using HxD editor back in my old days which led me to believe that, maybe i do
really need to edit the content (or the bytes of this zip file) after all, but first i do not have HxD in this laptop, so i did the most simplest thing to do which was to open it in a Hex file editor online, now i opened the zip file in that browser, and searched first on the '09' byte values, it returned two results, so that's correct, question is, what is it trying to say?, as far as i know i only know bruteforcing, and this has led me 
to think very carefully as to what it wants which might be something that i never tried yet, so i asked AI for this one, and told me that the deflate method was wrong, essentially the original zip content has no password to begin with, but by modifying the deflate method into '09', the zip file now assumes that the flag.txt requires a password to be extracted, but in actuality does not have one, which is why my bruteforce method using john the ripper failed miserably, with that insight, i modified it from '09' to '08', opened it again, and i was able to get the flag (

![Image3](image3.png)
 

![Image4](image4.png)
 

![Image5](image5.png)

)
