import java.util.ArrayList;
import java.util.List;

/**
 * Holds the vocabulary data. Later you could replace this with
 * loading from a CSV or JSON file.
 */
public class WordList {

    public static List<Word> a1Words() {
        List<Word> words = new ArrayList<>();

        // Greetings & phrases
        words.add(new Word("Hallo", "hello"));
        words.add(new Word("Guten Tag", "good day"));
        words.add(new Word("Guten Morgen", "good morning"));
        words.add(new Word("Guten Abend", "good evening"));
        words.add(new Word("Tschüss", "bye"));
        words.add(new Word("Auf Wiedersehen", "goodbye"));
        words.add(new Word("Bitte", "please", "you're welcome"));
        words.add(new Word("Danke", "thank you", "thanks"));
        words.add(new Word("Entschuldigung", "sorry", "excuse me"));

        // Verbs
        words.add(new Word("sein", "to be"));
        words.add(new Word("haben", "to have"));
        words.add(new Word("kommen", "to come"));
        words.add(new Word("wohnen", "to live"));
        words.add(new Word("sprechen", "to speak"));
        words.add(new Word("lernen", "to learn"));
        words.add(new Word("arbeiten", "to work"));
        words.add(new Word("machen", "to do", "to make"));
        words.add(new Word("gehen", "to go"));
        words.add(new Word("trinken", "to drink"));
        words.add(new Word("essen", "to eat"));

        // Nouns
        words.add(new Word("der Name", "name"));
        words.add(new Word("das Land", "country"));
        words.add(new Word("die Stadt", "city"));
        words.add(new Word("die Sprache", "language"));
        words.add(new Word("der Beruf", "profession", "job"));
        words.add(new Word("die Familie", "family"));
        words.add(new Word("der Mann", "man"));
        words.add(new Word("die Frau", "woman"));
        words.add(new Word("das Kind", "child"));
        words.add(new Word("der Freund", "friend", "friend (male)"));
        words.add(new Word("die Freundin", "friend", "friend (female)"));
        words.add(new Word("das Haus", "house"));
        words.add(new Word("die Wohnung", "apartment", "flat"));
        words.add(new Word("der Tisch", "table"));
        words.add(new Word("der Stuhl", "chair"));
        words.add(new Word("das Buch", "book"));
        words.add(new Word("der Stift", "pen"));
        words.add(new Word("das Wasser", "water"));
        words.add(new Word("der Kaffee", "coffee"));
        words.add(new Word("der Tee", "tea"));
        words.add(new Word("das Brot", "bread"));
        words.add(new Word("der Apfel", "apple"));

        // Question words
        words.add(new Word("wer", "who"));
        words.add(new Word("was", "what"));
        words.add(new Word("wo", "where"));
        words.add(new Word("woher", "where from"));
        words.add(new Word("wohin", "where to"));
        words.add(new Word("wann", "when"));
        words.add(new Word("wie", "how"));
        words.add(new Word("warum", "why"));

        return words;
    }
}
