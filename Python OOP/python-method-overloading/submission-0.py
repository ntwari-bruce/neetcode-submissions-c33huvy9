class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(self, *args: str) -> str:
        if len(args) == 1:
            return args[0].upper()
        elif len(args) == 2:
            arg1, arg2 = args
            return arg1 + arg2




# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
