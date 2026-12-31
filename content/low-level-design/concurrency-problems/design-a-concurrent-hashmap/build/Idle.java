// Exercise 3: each call carries one range at most. Run it with: java Idle.java
class Idle {
    static void show(SignMap<Integer, Integer> map, int entries) {
        int signs = 0, found = 0;
        for (int i = 0; i < map.bins.length(); i++) if (map.bins.get(i) instanceof SignMap.Sign) signs++;
        for (int k = 0; k < entries; k++) if (map.get(k) != null) found++;
        System.out.printf("%d entries: %d bins, %d of them with a sign, %d found%n", entries, map.bins.length(), signs, found);
    }

    public static void main(String[] args) {
        var map = new SignMap<Integer, Integer>(64, 16, 1);
        for (int k = 0; k < 52; k++) {
            map.put(k, k, false);
            if (k >= 46 && k < 51) show(map, k + 1);
        }
    }
}
