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
        res = re.search(s, v)
        if res:
            #print(res.group())
            lst.append(res.group())
    return lst


def findOtherLetterWords(vocab, groupe):
    s = "\\b([" + groupe + "]*)\\b"
    #print(s)

    lst = []
    for v in vocab:
        #print(v)
        res = re.match(s, v)
        #print(res)
        if res.group():
            #print(v)
            lst.append(v)
            #continue
        #print(v)
        #lst.append(v)
    #print(lst)
    return lst


def removeNotLetter(vocab):
    s = "((.*)[-_'](.*))"
    #print(s)

    lst = []
    for v in vocab:
        #print(v)
        res = re.match(s, v)
        #print(res)
        if res:
            #print(v)
            #lst.append(v)
            continue
        #print(v)
        lst.append(v)
    #print(lst)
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
    vocab = findMostLetterWords(vocab, args.most_letter)
    print("match words is %d" % len(vocab))
    #print(vocab)

    print("find other letter words...  ", end='')
    vocab = findOtherLetterWords(vocab, args.letter_groupe + args.most_letter)
    print("rest is %d words" % len(vocab))
    #print(vocab)
    
    print("remove not letter words...  ", end='')
    vocab = removeNotLetter(vocab)
    print("rest is %d words" % len(vocab))
    #print(vocab)
    #findChainWords2(vocab, args.letter_count)

    print("list of words...  ", end='\r\n\r\n')
    vocab = sortList(vocab)
    #print(vocab)
    i = 0
    for v in vocab:
        print("%-15s" % v, end = " ")
        i = (i + 1) % 5
        if i == 0:
            print('')
    
