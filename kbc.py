# que=["capital of india? \na)Mumbai b)Pune c)Kolkata d)Delhi\n","In the Hindu epic Ramayana, whose voice did the demon Maricha impersonate to trick Lakshmana?\na) Ravana b) Ramac) Dasaratha d) Hanuman","Which Indian state is known as the \"Land of Five Rivers\"?\n a)Haryana b)Punjab c)UP d)Gujurat\n",]
# ans=["d","b","b"]
# n=len(que)
# amount=100

# #logic start from here
# for i in range(n):
#   print(que[i])
#   res=input("enter the correct option:")
#   if(res==ans[i]):
#     print("answer is correct and u have won :",amount*10,"rupees\n")
#     amount=amount*10
#   else:
#     print("answer is wrong and game is the end ,U won:",amount,"rupees\n")
#     break;  
# #after game ending loop
# print("game end! your cash prize is:",amount)

questions = [
  
    ["Which city is known as the 'Diamond City' of India?", "Surat", "Mumbai", "Jaipur", "Nagpur", 1],
    ["Which of these is the national bird of India?", "Sparrow", "Parrot", "Peacock", "Eagle", 3],
    ["What is the color of the 'Ashoka Chakra' in the Indian National Flag?", "Black", "Navy Blue", "Green", "Saffron", 2],
    ["Which planet is known as the 'Red Planet'?", "Venus", "Mars", "Jupiter", "Saturn", 2],
    
 
    ["Which is the longest river in the world?", "Amazon", "Nile", "Ganga", "Mississippi", 2],
    ["Who was the first woman Prime Minister of India?", "Pratibha Patil", "Sarojini Naidu", "Indira Gandhi", "Sushma Swaraj", 3],
    ["In which year did India win its first Cricket World Cup?", "1975", "1983", "2011", "2007", 2],
    ["Which Indian state has the longest coastline?", "Maharashtra", "Tamil Nadu", "Gujarat", "Kerala", 3],
    
   
    ["Which language is primarily used for the V8 Engine in Google Chrome?", "Python", "Java", "C++", "JavaScript", 3],
    ["In MongoDB, what is the equivalent of a 'Table' in SQL?", "Document", "Collection", "Database", "Schema", 2],
    ["Which of these is a JavaScript library for building user interfaces?", "Express", "Node", "React", "MongoDB", 3],
    ["What does CSS stand for in web development?", "Creative Style System", "Cascading Style Sheets", "Computer Style Sheets", "Colorful Style System", 2],

    ["Which device converts Chemical Energy into Electrical Energy?", "Motor", "Generator", "Battery", "Transformer", 3],
    ["In a transformer, which part helps in reducing Eddy Current losses?", "Core Lamination", "Copper Winding", "Transformer Oil", "Conservator", 1],
    ["Which logic gate is known as the 'Universal Gate'?", "AND", "OR", "NAND", "NOT", 3],
    ["Who is considered the 'Father of Artificial Intelligence'?", "John McCarthy", "Alan Turing", "Elon Musk", "Charles Babbage", 1]
]
levels = [
    1000,      # Level 1
    2000,      # Level 2
    3000,      # Level 3
    5000,      # Level 4
    10000,     # Level 5 (Milestone 1)
    20000,     # Level 6
    40000,     # Level 7
    80000,     # Level 8
    160000,    # Level 9
    320000,    # Level 10 (Milestone 2)
    640000,    # Level 11
    1250000,   # Level 12
    2500000,   # Level 13
    5000000,   # Level 14
    10000000,  # Level 15 (1 Crore)
    70000000   # Level 16 (7 Crore)
]
money=0
for i in range (0,len(questions)):
  question=questions[i]
  print(f"the question for rupees {levels[i]}\n")
  print(question[0])
  print(f"1.{question[1]}           2.{question[2]}")
  print(f"3.{question[3]}           4.{question[4]}")
  
  reply=int(input("Enter the answer 1-4: "))
  if(question[-1]==reply):
    print(f"correct answer,you have won:{levels[i]}\n")
    if(i==4):
      money=10000
    elif(i==9):
      money=320000
    elif(i==14):
      money=10000000    
  else:
    print("wrong ans.you won from this game is",money,"rupees")

