A Python script that encodes and decodes text messages using a simple character scrambling algorithm.
How it works:
Encoding — for each word of 3 or more characters, a random letter is added to the front and back, and the first character is moved to the end. For words under 3 characters, the first two characters are swapped.
Decoding — reverses the process by stripping the random characters from both ends and restoring the original first character to its position.
Modules used:

random — for generating random characters
string — for accessing ASCII letter sets
