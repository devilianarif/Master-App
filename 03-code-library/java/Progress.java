/** Pure reference utility; not a game or application engine. */
public final class Progress {
    private Progress() {}
    public static Double normalize(Double value) {
        if (value == null || !Double.isFinite(value)) return null;
        return Math.max(0.0, Math.min(100.0, value));
    }
    public static void main(String[] args) {
        if (!normalize(-1.0).equals(0.0) || !normalize(120.0).equals(100.0)
            || !normalize(37.0).equals(37.0) || normalize(null) != null
            || normalize(Double.NaN) != null) throw new AssertionError("normalize");
        System.out.println("Java reference: PASS");
    }
}
