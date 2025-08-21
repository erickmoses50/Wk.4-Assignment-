def file_read_write_challenge():
    """
    Program that reads a file, modifies its content, and writes to a new file
    with comprehensive error handling.
    """
    
    # Get filename from user
    while True:
        try:
            filename = input("Enter the filename to read: ").strip()
            if not filename:
                print("❌ Filename cannot be empty. Please try again.")
                continue
            break
        except KeyboardInterrupt:
            print("\n\n👋 Operation cancelled by user.")
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return
    
    # Read the file with error handling
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        print(f"✅ Successfully read '{filename}'")
        
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
        return
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{filename}'.")
        return
    except UnicodeDecodeError:
        print(f"❌ Error: Could not decode the file '{filename}'. It might be a binary file.")
        return
    except IsADirectoryError:
        print(f"❌ Error: '{filename}' is a directory, not a file.")
        return
    except Exception as e:
        print(f"❌ Unexpected error reading file: {e}")
        return
    
    # Modify the content (example: convert to uppercase and add line numbers)
    modified_content = modify_content(content)
    
    # Get output filename from user
    while True:
        try:
            output_filename = input("Enter the output filename: ").strip()
            if not output_filename:
                print("❌ Output filename cannot be empty. Please try again.")
                continue
            
            # Check if output file already exists
            if output_filename == filename:
                print("⚠️  Output filename is the same as input. This will overwrite the original file.")
                confirm = input("Are you sure? (yes/no): ").strip().lower()
                if confirm not in ['yes', 'y']:
                    continue
            
            break
        except KeyboardInterrupt:
            print("\n\n👋 Operation cancelled by user.")
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return
    
    # Write to the new file with error handling
    try:
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        print(f"✅ Successfully wrote modified content to '{output_filename}'")
        print(f"📊 Original file size: {len(content)} characters")
        print(f"📊 Modified file size: {len(modified_content)} characters")
        
    except PermissionError:
        print(f"❌ Error: Permission denied to write to '{output_filename}'.")
    except Exception as e:
        print(f"❌ Unexpected error writing file: {e}")

def modify_content(content):
    """
    Modify the file content - this is where you can customize the transformation.
    Current implementation: Adds line numbers and converts to uppercase.
    """
    if not content:
        return "File was empty."
    
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        # Add line number and convert to uppercase
        modified_line = f"{i:3d}. {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def main():
    """Main function to run the program."""
    print("📁 File Read & Write Challenge 📁")
    print("=" * 40)
    
    while True:
        file_read_write_challenge()
        
        # Ask if user wants to process another file
        try:
            another = input("\nDo you want to process another file? (yes/no): ").strip().lower()
            if another not in ['yes', 'y', '']:
                print("👋 Goodbye!")
                break
            print()
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception:
            print("👋 Goodbye!")
            break

if __name__ == "__main__":
    main()