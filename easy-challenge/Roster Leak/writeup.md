# Roster Leak

This challenge already gives a hint of authorization exploits in the backend which is not accounted for
so the website provides

![Image](image.png)

our id, name, role, and notes, the instruction then says the commander's records is in the vault (which means we have to access it), but how?

For this, i didn't used any hints and i started probing into the view page source

![Image2](image2.png)

and found
a javascript file belonging to the website (app.js)

![Image3](image3.png)

Now what's interesting here is that, it shows us how the website fetches the data of ours and the format for it (header) along with the payload, when i saw the "/api/users/${me.id}" fetch method, my first question is:

Am i able to access the other id of the other accounts?, so i tried it, starting from 1 and long and behold

![Image4](image4.png)

the flag was there
