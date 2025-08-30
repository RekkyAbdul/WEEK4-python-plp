# Program to read and write a modified version of a  new file
# open a new file and write to it
input_file = input( 'enter the name ofthe file to read:')
try:
        with open (input_file, "r") as f:
                content = f.read()

        # modify the content
        modified_content = content.lower()
        output_file = modified_content
        
        with open("output_file","w") as f:
                f.write(modified_content)
        print(f"modified file has been create '{output_file}'.")

except FileNotFoundError:
        print(f"The file :'{input_file}' does not exist.")
         