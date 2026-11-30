# Fort Pilar Archive

This challenge instructs us that this serves as a public document for normal users to visit, however it tells us
that the commander's seal is kept in an archived root folder that cannot be accessed via normal means.

![Image](image.png)

There are clues to this challenge:
- the doc.php accepts parameters but filters '../' to avoid traversal path attacks in the website
- if the hint wasn't used, either the hacker thinks the filter is doing removing '../' in the part of the parameter multiple times, not once, so a "....//" is written in the parameter, will become -> "../" (a missed edge case) which allows a exploit to happen

So my assumption led me to this obvious exploit which i tried, which is found in the 

![Image2](image2.png)

 which i was able to find the flag.txt (before this, the file name could be somewhere in the three public documents, but that was not the case which led me to waste time)
