import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;

public class Main {
    @FunctionalInterface
    interface Shipping {
        long fee(long subtotal);
    }

    static long total(long subtotal, Shipping shipping) {
        return subtotal + shipping.fee(subtotal);
    }

    public static void main(String[] args) throws Exception {
        Map<String, Shipping> methods = Map.of(
            "standard", amount -> amount >= 500_000 ? 0 : 30_000,
            "express", amount -> 50_000
        );
        var rows = Files.readAllLines(Path.of("cases.csv"));
        for (String row : rows.subList(1, rows.size())) {
            String[] fields = row.split(",");
            Shipping shipping = methods.get(fields[0]);
            if (shipping == null) throw new IllegalArgumentException(fields[0]);
            long actual = total(Long.parseLong(fields[1]), shipping);
            if (actual != Long.parseLong(fields[2])) {
                throw new AssertionError(row + " got " + actual);
            }
        }
        System.out.println((rows.size() - 1) + " cases passed");
    }
}
