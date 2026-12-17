import java.util.List;

/**
 * A German word together with all accepted English translations.
 */
public class Word {
    private final String german;
    private final List<String> translations;

    public Word(String german, String... translations) {
        this.german = german;
        this.translations = List.of(translations);
    }

    public String getGerman() {
        return german;
    }

    /** Accepts any one of the valid translations, ignoring case and extra spaces. */
    public boolean isCorrect(String answer) {
        String cleaned = answer.trim();
        for (String translation : translations) {
            if (translation.equalsIgnoreCase(cleaned)) {
                return true;
            }
        }
        return false;
    }

    /** All valid translations as one string, e.g. "please / you're welcome". */
    public String getTranslationsText() {
        return String.join(" / ", translations);
    }
}
