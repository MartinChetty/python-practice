#word="xlearning"
def check_for_word():
    word="learning"
    with open("File(Practice1).txt","r") as f:
        data=f.read()
        if(data.find(word) != -1):     #In the If condition also write like 'word in data'
            print("learning word: Found in the file..")
        else:
            print("learning word: Not Found in the file..")
        
def check_for_line():
    word="xlearning"
    data=True
    line_no=1
    with open("File(Practice1).txt","r") as f:
        while data:
            data=f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1
    return -1

#check_for_word()
print(check_for_line())