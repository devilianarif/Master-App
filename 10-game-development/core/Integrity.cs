using System;
namespace MasterApp.Game.Reference {
    // Pure reference model; no Unity dependencies or implicit repair.
    public sealed class Integrity {
        public int Maximum { get; }
        public int Current { get; private set; }
        public bool Destroyed => Current == 0;
        public Integrity(int maximum) {
            if (maximum <= 0) throw new ArgumentOutOfRangeException(nameof(maximum));
            Maximum = maximum;
            Current = maximum;
        }
        public int Damage(int amount) {
            if (amount < 0) throw new ArgumentOutOfRangeException(nameof(amount));
            int applied = Math.Min(Current, amount);
            Current -= applied;
            return applied;
        }
        public int Repair(int amount) {
            if (amount < 0) throw new ArgumentOutOfRangeException(nameof(amount));
            if (Destroyed) return 0;
            int applied = Math.Min(Maximum - Current, amount);
            Current += applied;
            return applied;
        }
    }
}
