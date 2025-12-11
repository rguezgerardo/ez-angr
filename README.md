# ez-angr
A small wrapper around the angr framework that makes it easier to use symbolic execution to find inputs for binaries. 

## Motivation
Manually setting up angr scripts can become repetitive and annoying, which is why I have developed ez-angr!! A reverse engineer can now use this script either through CLI or GUI to get the flag!!!

For CLI, it solves for inputs using stdout substring (--find-str) or code addresses (--find-addr), with optional --avoid-*. 
For GUI, thin Tk wrapper is used around the same core solve() function (same as CLI, but in GUI form!). 

How can this tool assist you in your reverse engineering (or program understanding) journey? 
- It will help you quickly learn which inputs reach a particular branch/function. 
- Useful for CTF-ish "find the password / win function" challenges.

## Installation/Requirements
Python version used is 3.12.3 (also tested and works on python 3.13.7). If you do not have angr installed, then pip install angr. If wanting to use the GUI, then pip install python3-tk as well. 
I would recommend setting up a virtual environment for this program. First, do: python3 -m venv venv. Then: source venv/bin/activate. After these two commands, you can pip angr or/and other dependencies to your hearts content!

## Usage Example
Every example can be viewed in the examples folder. 
### Example 1: toy_bin 
python3 ez_angr_main.py solve ./examples/toy_bin \
    --stdin \
    --input-len 16 \
    --find-str SUCCESS

Expected output: FLAG{TEST}

### Example 2: win_bin
First use obj_dump to see the appropriate addresses. 

python3 ez_angr_main.py solve ./win_bin \                                              
    --stdin \
    --input-len 16 \
    --find-addr 0x100000460 \
    --avoid-addr 0x10000047c
*addresses may differ depending how/where you compiled! --find-addr assumes non-PIE binaries or correct rebased address. 

Expected output: opensesame

I had issues running GUI through my virtual machine (Ubuntu linux). GUI does work on my mac machine. YMMV. 

## Academic Integrity / External tools and code
For your reference, here is the URL for the angr github repo, which is what this project is based on: https://github.com/angr/angr

ChatGPT was used as a coding assistant, specifically used in fixing bugs I was spending more than 15 minutes debugging on my own (mainly the GUI...). ALL CODE was reviewed, tested, and edited by myself. 

## Video Link 
Share link: https://asu.zoom.us/rec/share/F559-s69EVWIhWlnU-uuvv_c-SfLC1WBB40i3fuqXBwyft5WX_RIfHB6EQkBeHbT.Yzjactfjzzj22YOP
Passcode: 15.0tJqz
