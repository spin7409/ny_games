import sys
import os
import argparse
import re



def readFile2List(file):
    with open(file) as f:
        lines = f.read().splitlines()
    # all item to lowercase
    lower_lines = [item.lower() for item in lines]
    return lower_lines


def deleteUnusedLetter(vocab, out_of_alphabet):
    s = "\\b([" + out_of_alphabet + "]*)\\b"
    s2 = "\\b(.)+\\b"
    lst1 = []
    lst2 = []
    for v in vocab:
        res = re.search(s, v)
        if res.group():
            lst1.append(res.group())
    for v in lst1:
        res = re.search(r"\b(.*[-'_A-Z].*)\b", v)
        if res:
            continue
        res = re.search(r"\b(.{1,5})\b", v)
        if res: 
            continue
        lst2.append(v)
    return lst2


def deleteNeighbor(vocab, groupe):
    groupe = groupe.split(',')

    s = ''
    symb_or = 0
    for g in groupe:
        for i in range(3):
            for k in range(3):
                if symb_or != 0:
                    s = s + '|'
                        
                s = s + '(' + g[i] + g[k] + ')'
                symb_or = 1
    s = "\\b((.*)(" + s + ")(.*))\\b"

    lst = []
    for v in vocab:
        res = re.match(s, v)
        if res:
            continue

        lst.append(v)

    return lst


def checkList(lst, symbols):
    s = ''.join(lst)

    for i in range(len(symbols)):
        for c in s:
            if c == symbols[i]:
                i = i + 1
                break;
        else:
            return 0
           
    return 1
            

def nextChain2(vocab, lst_val, new_word):
    w = lst_val[-1]
    letter = w[-1:]
    
    for i in range(len(vocab)):
        if new_word[0] != w[-1:]:
            continue
        if new_word in lst_val:
            continue
        #if vocab[i] == new_word:
        #    continue
        return i
    else:
        return -1   



def findChainWords2(vocab, deep):
    percent = 0
    old_percent = 100
    i = 0
    lst_cnt = 0
    idx = 0
    
    print("start find", end="\r\n\r\n")
    
    test = 0
    
    exit_state = 0
    new_cahin = 1
    
    lst_out = []
    lst_val = []
    lst_idx = []
            
    while exit_state == 0: # and test < 11118250:
        
        while idx >= len(vocab) or len(lst_val) >= deep:
            if len(lst_idx) > 0:
                idx = lst_idx[-1]
                lst_idx.pop(-1)
                
                if len(lst_val) > 0:
                    lst_val.pop(-1)
                else: 
                    new_cahin = 1
                    break;
                    
                if len(lst_idx) == 0:
                   new_cahin = 1
                continue
            else:
                exit_state = 1
                print("stop")
                return;
        
        
        if new_cahin == 1:
            lst_out = []
            lst_val = []
            lst_idx = []
            lst_val.append(vocab[idx])
            lst_idx.append(idx + 1)
            
            idx = 0
            new_cahin = 0
        
        test = test + 1
        

        if nextChain2(vocab, lst_val, vocab[idx]) >= 0:
            lst_val.append(vocab[idx]) 
            lst_idx.append(idx + 1)
            idx = 0

            if checkList(lst_val, args.letter_groupe.replace(',',"")) == 1:
                print("FIND: %s" % (lst_val))

                idx = len(vocab)
                continue
            continue
          
        idx = idx + 1
        
    return 0




if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='parse letter')
    parser.add_argument('vocab_name', type=str, help='vocabulary file name')
    parser.add_argument('letter_groupe', type=str, help='letter groupe')
    parser.add_argument('letter_count', type=int, help='letters maximum count')

    args = parser.parse_args()
    print(args.vocab_name)
    print(args.letter_groupe)
    print(args.letter_count)
    
    vocab = readFile2List(args.vocab_name)
    print("vocabulary  has %d string" % len(vocab))

    print("find match words...  ", end='')
    vocab = deleteUnusedLetter(vocab, args.letter_groupe.replace(',',"").lower())
    print("match words is %d" % len(vocab))

    print("delete neighbor words...  ", end='')
    vocab = deleteNeighbor(vocab, args.letter_groupe.lower())
    print("rest is %d words" % len(vocab))
    
    findChainWords2(vocab, args.letter_count)

    
    
