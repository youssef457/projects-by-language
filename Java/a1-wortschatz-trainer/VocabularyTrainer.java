import java.util.List;
import java.util.Scanner;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Console quiz that tests German A1 vocabulary.
 * Compile: javac *.java
 * Run:     java VocabularyTrainer
 */
public class VocabularyTrainer {

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<Word> words = WordList.a1Words();

        System.out.print("Enter your name: ");
        String name = scanner.nextLine().trim();

        int rounds = askForRounds(scanner, words.size());
        int score = runQuiz(scanner, words, rounds);

        System.out.printf("%s, your final score is %d out of %d.%n", name, score, rounds);
        scanner.close();
    }

    /** Keeps asking until the user enters a whole number between 1 and max. */
    private static int askForRounds(Scanner scanner, int max) {
        while (true) {
            System.out.printf("How many words do you want to be quizzed on? (1-%d): ", max);
            String input = scanner.nextLine().trim();
            try {
                int rounds = Integer.parseInt(input);
                if (rounds >= 1 && rounds <= max) {
                    System.out.printf("You chose %d out of %d words.%n", rounds, max);
                    return rounds;
                }
            } catch (NumberFormatException e) {
                // not a number, fall through to the error message
            }
            System.out.printf("Please enter a number between 1 and %d.%n", max);
        }
    }

    /** Asks 'rounds' random words (no repeats) and returns the score. */
    private static int runQuiz(Scanner scanner, List<Word> words, int rounds) {
        int score = 0;

        for (int i = 0; i < rounds; i++) {
            int randomIndex = ThreadLocalRandom.current().nextInt(words.size());
            Word word = words.remove(randomIndex); // remove so it can't come up again

            System.out.printf("What is \"%s\" in English? ", word.getGerman());
            String answer = scanner.nextLine();

            if (word.isCorrect(answer)) {
                score++;
                System.out.printf("Correct! Your score is now %d.%n", score);
            } else {
                System.out.printf("Sorry, wrong. \"%s\" means \"%s\". Your score is still %d.%n",
                        word.getGerman(), word.getTranslationsText(), score);
            }
        }
        return score;
    }
}
