# Welcome to My Cat Data
***

## Task
What is the problem? And where is the challenge?

Build a simplified version of the command-line `cat` utility (`my_cat`) that reads 
one or more files passed as command-line arguments and writes their contents sequentially 
to standard output. The main challenge is reading multiple input files cleanly in order 
without handling extra command-line flags or introducing unwanted extra newlines.

## Description
How have you solved the problem?

The program is implemented in Python (`ex00/my_cat.py`) using the `sys` module to iterate over 
file paths provided in `sys.argv[1:]`. For each argument, it opens the file, reads its contents, 
and prints them directly to standard output (`end=""`) so multiple files are concatenated accurately 
in the exact order passed.

## Installation
How to install your project? npm install? make? make re?

No external packages or build tools are required. Make sure Python 3 is available in your environment:

```bash
python3 --version

```

## Usage
How does it work?

Run my_cat with one or more file paths as arguments to print their contents to standard output:

```Bash
python3 ex00/my_cat.py file1 file2

```
### The Core Team

Foudike ndam Ahmed (ahmed_f)

<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
