import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",
    "I scream, you scream, we all scream for ice cream.",
]
def calculate_accuracy(sentence,a):
    d=input("do you want to check your accuracy in words by words or character by character? (w/c/wc)").lower()
    if d == "w":
        words=sentence.split()
        user_words=a.split()
        correct_words=sum(1 for s,u in zip(words,user_words) if s==u) #zip is used to compare 2 lists word by word and then sum is used to count the number of correct words
        # s is used for word in sentence and u is used for word in user input
        #   OR it is similar to the code below but the above code is more efficient and concise as we are using comprehension technique


        # basically zip is used to compare 2 strings character by character and compare 2 lists word by word actualy it doesnt compare and gives true or false it simply pairs the elements of 2 lists and then we can use the paired elements to compare and count the number of correct words or characters like 'h' and 'h' for "hello" and "hallo" (2 strings basically) are paired together and then we can compare them and count the number of correct characters or words and  in ['hello', 'world'] and ['hello', 'python'] the word 'hello' and 'hello' are paired together and then we can compare them and count the number of correct words which is 1 in this case and the word 'world' and 'python' are paired together and then we can compare them and count the number of correct words which is 0 in this case so the total number of correct words is 1+0=1 and the accuracy is calculated by (correct_words/len(words))*100

        # for user_word in user_words:
        #     if user_word in words:
        #         correct_words += 1

        word_accuracy = (correct_words / len(words)) * 100
        print("word accuracy is:")
        
        return word_accuracy
    elif d == "c":
        correct_chars = sum(1 for s, u in zip(sentence, a) if s == u) #zip is used to compare 2 strings character by character and then sum is used to count the number of correct characters 
        # s is used for character in snentence and u is used for character in user input
        # if s==u then it produces a 1 each time and the sum function is ued to count the number of correct characters like if s='h' and u='h' then it produces a 1 and if s='e' and u='a' then it produces a 0 and the sum function counts the number of 1's which is the number of correct characters example: sentence="hello" and user input="hallo" then 'h'=='h' produces 1, 'e'=='a' produces 0, 'l'=='l' produces 1, 'l'=='l' produces 1, 'o'=='o' produces 1 so the sum([1,0,1,1,1])=4 which is the number of correct characters and the accuracy is calculated by (correct_chars/len(sentence))*100
        char_accuracy = (correct_chars / len(sentence)) * 100
        print("character accuracy is:")
        
        return char_accuracy
    elif d == "wc":
        words=sentence.split()
        user_words=a.split()
        correct_words=sum(1 for s,u in zip(words,user_words) if s==u) 
        accuracy_1= (correct_words / len(words)) * 100
        correct_chars = sum(1 for s, u in zip(sentence, a) if s == u)
        accuracy_2= (correct_chars / len(sentence)) * 100
        e=input("do you want your accuracy as an average of both words and characters or separately or both single and combined? (q/w/e)").lower()
        if e == "q":
            average_accuracy = (accuracy_1 + accuracy_2) / 2
            print("average accuracy is:")
            return average_accuracy
        elif e == "w":
            return accuracy_1, accuracy_2 #why python returns multiple values thenn it returns them as tuple
        elif e == "e":
            return accuracy_1, accuracy_2, (accuracy_1+accuracy_2)/2
        else:
            print("Invalid input! Please enter 'q' or 'w' or 'e'.")
            return calculate_accuracy(sentence,a) # if the user enters an invalid input then we call the function again to ask the user for a valid input
        
    else:
        print("Invalid input! Please enter 'w' for word by word or 'c' for character by character.")
        return calculate_accuracy(sentence,a) # if the user enters an invalid input then we call the function again to ask the user for a valid input

def typing_test():
    sentence= random.choice(sentences)
    print("Type the following sentence:")
    print(sentence)
    input("enter when you are ready !")
    print("Start typing now!")
    start_time = time.time() # measure the start time in seconds
    a = input()
    end_time = time.time() # measure the end time in seconds
    time_taken = end_time - start_time 
    words_typed=len(a.split())
    print("number of words typed:",words_typed)
    print("number of characters typed:",len(a))
    print("Time taken to type the sentence:", time_taken, f" in seconds and {time_taken/60} in minutes")
    print("do you want to check your accuracy? (yes/no)")
    if input().lower() == "yes":
        accuracy = calculate_accuracy(sentence, a)
        if isinstance(accuracy, tuple):# accuracy me value store ho rahi hai to isinstance method checks if accuracy is a tuple or not

            print(f"Accuracy (word by word): {accuracy[0]:.2f}%")# accuracy me values store ho rhi hai to accuracy[0] is the first value of the tuple i.e. accuracy_1 and accuracy[1] is the second value of the tuple i.e. accuracy_2
            print(f"Accuracy (character by character): {accuracy[1]:.2f}%")
            if len(accuracy) == 3: # if the length of the tuple is 3 then it means that the user has chosen to get the average accuracy as well
                print(f"Average Accuracy: {accuracy[2]:.2f}%")

        else:
            print(f"Accuracy: {accuracy:.2f}%")
    else:
        exit()

typing_test()