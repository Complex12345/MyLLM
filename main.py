from tokenizer import Tokenizer
def main():
    tokenizer = Tokenizer()
    
    result: list = tokenizer.parse("dataset/the-verdict.txt")
    print(result)
    


if __name__ == "__main__":
    main()
