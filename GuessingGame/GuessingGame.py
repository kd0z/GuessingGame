# [Kogee Dozier]
# [CIS261]
# Lab: Guessing Game

import random

def display_heading():
        """
            Display the heading for the guessing game
                """
                    # TODO: Display the game heading
                        # Hint: Look at the sample output to see the exact message
                            pass


                        def play_game(limit):
                                """
                                    Play one round of the guessing game
                                        
                                        Args:
                                                limit: The upper limit for the random number (1 to limit)
                                                    """
                                                        # TODO: Generate a random number between 1 and limit
                                                            # secret_number = random.randint(1, limit)
                                                                
                                                                # TODO: Display the range message
                                                                    # Example: "I'm thinking of a number from 1 to [limit]"
                                                                        
                                                                        # TODO: Initialize a counter for number of tries
                                                                            # tries = 0
                                                                                
                                                                                # Guessing loop - continues until user guesses correctly
                                                                                    while True:
                                                                                                # TODO: Prompt user for their guess
                                                                                                        # user_guess = int(input("Your guess: "))
                                                                                                                
                                                                                                                # TODO: Increment the tries counter
                                                                                                                        # tries += 1
                                                                                                                                
                                                                                                                                # TODO: Compare guess to the random number and provide feedback
                                                                                                                                        if user_guess == secret_number:
                                                                                                                                                        # TODO: Display success message with number of tries
                                                                                                                                                                    # Example: "You guessed it in [tries] tries."
                                                                                                                                                                                break
                                                                                                                                                                                    elif user_guess > secret_number:
                                                                                                                                                                                                    # TODO: Display "Too high." message
                                                                                                                                                                                                                pass
                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                    # TODO: Display "Too low." message  
                                                                                                                                                                                                                                                pass


                                                                                                                                                                                                                                            def main():
                                                                                                                                                                                                                                                    """
                                                                                                                                                                                                                                                        Main program function
                                                                                                                                                                                                                                                            """
                                                                                                                                                                                                                                                                # Part 1: Call function to display the heading
                                                                                                                                                                                                                                                                    # TODO: Call the display_heading function
                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                        # Part 2: Main game loop
                                                                                                                                                                                                                                                                            while True:
                                                                                                                                                                                                                                                                                        # TODO: Prompt user for the limit
                                                                                                                                                                                                                                                                                                # TODO: Convert input to integer
                                                                                                                                                                                                                                                                                                        # limit = 
                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                # TODO: Call play_game function with the limit
                                                                                                                                                                                                                                                                                                                        # play_game(limit)
                                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                # TODO: Ask if user wants to play again (y/n)
                                                                                                                                                                                                                                                                                                                                        # play_again = 
                                                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                                # TODO: Check if user wants to quit
                                                                                                                                                                                                                                                                                                                                                        if play_again.lower() == 'n':
                                                                                                                                                                                                                                                                                                                                                                        break
                                                                                                                                                                                                                                                                                                                                                                            # If 'y', the loop continues automatically
                                                                                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                                                                # TODO: Display goodbye message
                                                                                                                                                                                                                                                                                                                                                                                    # Example: "Bye!"
                                                                                                                                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                                                                                                                                        # Optional: Add pause before program ends (matches sample output)
                                                                                                                                                                                                                                                                                                                                                                                            # input("Press any key to continue . . .")


                                                                                                                                                                                                                                                                                                                                                                                            if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                                                                                                                    main()

