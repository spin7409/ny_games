import sys
import os
import argparse
import re



def readFile2List(file):
    with open(file) as f:
        lines = f.read().splitlines()
    return lines


def findMostLetterWords(vocab, most_letter):
    s = "\\b((.*)" + most_letter + "(.*))\\b"
    lst = []

    for v in vocab:
        v = v.lower()
        res = re.search(s, v)
        if res:
            lst.append(res.group())
    return lst


def findOtherLetterWords(vocab, groupe):
    s = "\\b([" + groupe + "]*)\\b"

    lst = []
    for v in vocab:
        v = v.lower()
        res = re.match(s, v)

        if res.group():
            lst.append(v)
            #continue
        
    return lst


def removeNotLetter(vocab):
    s = "((.*)[-_'](.*))"

    lst = []
    for v in vocab:
        res = re.match(s, v)
        if res:
            continue
        lst.append(v)
    return lst


def sortList(lst):
    return sorted(lst, key=len, reverse=True)



if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='parse letter')
    parser.add_argument('vocab_name', type=str, help='vocabulary file name')
    parser.add_argument('most_letter', type=str, help='most letter')
    parser.add_argument('letter_groupe', type=str, help='letter groupe')

    args = parser.parse_args()
    print(args.vocab_name)
    print(args.most_letter)
    print(args.letter_groupe)

    vocab = readFile2List(args.vocab_name)
    print("vocabulary  has %d string" % len(vocab))

    print("find most letter words...  ", end='')
    vocab = findMostLetterWords(vocab, args.most_letter.lower())
    print("match words is %d" % len(vocab))

    print("find other letter words...  ", end='')
    vocab = findOtherLetterWords(vocab, args.letter_groupe.lower() + args.most_letter.lower())
    print("rest is %d words" % len(vocab))
    
    print("remove not letter words...  ", end='')
    vocab = removeNotLetter(vocab)
    print("rest is %d words" % len(vocab))

    print("list of words...  ", end='\r\n\r\n')
    vocab = sortList(vocab)

    i = 0
    for v in vocab:
        print("%-15s" % v, end = " ")
        i = (i + 1) % 5
        if i == 0:
            print('')
    
