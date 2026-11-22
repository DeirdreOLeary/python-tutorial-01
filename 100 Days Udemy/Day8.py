alphabet = [chr(i) for i in range(ord("a"), ord("z") + 1)]


def validate_direction(direction):
    if direction in ["encode", "decode"]:
        return True
    else:
        print("Invalid direction!")


def cipher(original_text, shift_amount, encode_or_decode):
    output_text = ""

    if encode_or_decode == "decode":
        shift_amount *= -1

    for original_letter in original_text:
        # Account for spaces and non-alphabetical characters
        if original_letter in alphabet:
            # Get the shifted index and convert for overflow beyond the alphabet range (i.e. i < 0 or i > 25)
            i = (alphabet.index(original_letter) + shift_amount) % len(alphabet)

            # Get the shifted letter
            output_text += alphabet[i]

        else:
            output_text += original_letter

    print(f"Here is the {encode_or_decode}d result: {output_text}")


# Run the cipher
should_continue = True

while should_continue:
    direction = (
        input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower().strip()
    )

    if validate_direction(direction):
        text = input("Type your message:\n").lower()
        shift = int(input("Type the shift number: \n"))

        cipher(original_text=text, shift_amount=shift, encode_or_decode=direction)

        restart = (
            input("Type 'yes' if you want to go again. Otherwise type 'no':\n")
            .lower()
            .strip()
        )
    if restart == "no":
        should_continue = False
        print("Goodbye!")
