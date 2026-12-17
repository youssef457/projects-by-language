import java.awt.*;
import java.math.BigDecimal;
import java.math.MathContext;
import java.util.Arrays;
import javax.swing.*;
import javax.swing.border.LineBorder;

public class Calculator {
    private final Color customLightGray = new Color(212, 212, 210);
    private final Color customDarkGray = new Color(80, 80, 80);
    private final Color customBlack = new Color(28, 28, 28);
    private final Color customOrange = new Color(255, 149, 0);

    private final String[] buttonValues = {
        "AC", "+/-", "%", "÷",
        "7", "8", "9", "×",
        "4", "5", "6", "-",
        "1", "2", "3", "+",
        "0", ".", "√", "="
    };
    private final String[] rightSymbols = {"+", "÷", "×", "-", "="};
    private final String[] topSymbols = {"AC", "+/-", "%"};

    private final JFrame frame = new JFrame("Calculator");
    private final JLabel displayLabel = new JLabel("0", JLabel.RIGHT);

    private double firstNumber = 0;
    private String operator = null;
    private boolean replaceDisplay = false;   // next digit starts a new number
    private boolean waitingForNumber = false; // operator chosen, no second number yet

    public Calculator() {
        displayLabel.setOpaque(true);
        displayLabel.setBackground(customBlack);
        displayLabel.setForeground(Color.WHITE);
        displayLabel.setPreferredSize(new Dimension(360, 100));
        show("0");

        JPanel buttonPanel = new JPanel(new GridLayout(5, 4));
        buttonPanel.setBackground(customBlack);

        for (String value : buttonValues) {
            JButton button = new JButton(value);
            button.setFont(new Font("Arial", Font.PLAIN, 30));
            button.setFocusable(false);
            button.setBorder(new LineBorder(customBlack));

            if (Arrays.asList(topSymbols).contains(value)) {
                button.setBackground(customLightGray);
                button.setForeground(customBlack);
            } else if (Arrays.asList(rightSymbols).contains(value)) {
                button.setBackground(customOrange);
                button.setForeground(Color.WHITE);
            } else {
                button.setBackground(customDarkGray);
                button.setForeground(Color.WHITE);
            }

            button.addActionListener(e -> press(value));
            buttonPanel.add(button);
        }

        frame.setLayout(new BorderLayout());
        frame.add(displayLabel, BorderLayout.NORTH);
        frame.add(buttonPanel, BorderLayout.CENTER);
        frame.setSize(360, 540);
        frame.setLocationRelativeTo(null);
        frame.setResizable(false);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setVisible(true);
    }

    void press(String value) {
        String text = displayLabel.getText();

        if (value.equals("AC")) {
            clearAll();
            show("0");
        } else if ("0123456789".contains(value)) {
            if (replaceDisplay || text.equals("0") || text.equals("Error")) {
                show(value);
            } else {
                show(text + value);
            }
            replaceDisplay = false;
            waitingForNumber = false;
        } else if (value.equals(".")) {
            if (replaceDisplay || text.equals("Error")) {
                show("0.");
            } else if (text.equals("√")) {
                show("√0.");
            } else if (!text.contains(".")) {
                show(text + ".");
            }
            replaceDisplay = false;
            waitingForNumber = false;
        } else if (value.equals("√")) {
            if (text.equals("0") || text.equals("Error")) {
                show("√"); // root first, number after
                replaceDisplay = false;
            } else if (!text.startsWith("√")) {
                showResult(Math.sqrt(Double.parseDouble(text)));
                waitingForNumber = false;
            }
        } else if (text.equals("√") || text.equals("Error")) {
            return; // there is no number to work with yet
        } else if (value.equals("+/-")) {
            show(format(-currentNumber()));
            waitingForNumber = false;
        } else if (value.equals("%")) {
            showResult(currentNumber() / 100);
            waitingForNumber = false;
        } else if (value.equals("=")) {
            if (waitingForNumber) {
                return;
            }
            double result = operator == null ? currentNumber() : calculate(currentNumber());
            operator = null;
            showResult(result);
        } else { // + - × ÷
            if (operator != null && !waitingForNumber) {
                double result = calculate(currentNumber());
                showResult(result);
                if (!Double.isFinite(result)) {
                    operator = null;
                    return;
                }
                firstNumber = result;
            } else if (operator == null) {
                firstNumber = currentNumber();
            }
            operator = value;
            show("0");
            replaceDisplay = true;
            waitingForNumber = true;
        }
    }

    String getDisplay() {
        return displayLabel.getText();
    }

    private double currentNumber() {
        String text = displayLabel.getText();
        if (text.startsWith("√")) {
            return Math.sqrt(Double.parseDouble(text.substring(1)));
        }
        return Double.parseDouble(text);
    }

    private double calculate(double secondNumber) {
        switch (operator) {
            case "+": return firstNumber + secondNumber;
            case "-": return firstNumber - secondNumber;
            case "×": return firstNumber * secondNumber;
            default:  return firstNumber / secondNumber;
        }
    }

    private void showResult(double result) {
        show(format(result));
        replaceDisplay = true;
    }

    private String format(double x) {
        if (!Double.isFinite(x)) { // division by zero or root of a negative number
            return "Error";
        }
        if (x == 0) {
            return "0";
        }
        // 12 significant digits, so 0.1 + 0.2 shows 0.3
        BigDecimal number = new BigDecimal(x).round(new MathContext(12)).stripTrailingZeros();
        if (Math.abs(x) >= 1e12 || Math.abs(x) < 1e-9) {
            return number.toString();
        }
        return number.toPlainString();
    }

    private void show(String text) {
        int size = text.length() <= 7 ? 80 : text.length() <= 11 ? 50 : 30;
        displayLabel.setFont(new Font("Arial", Font.PLAIN, size));
        displayLabel.setText(text);
    }

    private void clearAll() {
        firstNumber = 0;
        operator = null;
        replaceDisplay = false;
        waitingForNumber = false;
    }
}
