using System;
namespace MasterApp.Reference {
    public static class Progress {
        public static double? Normalize(double? value) {
            if (!value.HasValue || double.IsNaN(value.Value) || double.IsInfinity(value.Value)) return null;
            return Math.Max(0.0, Math.Min(100.0, value.Value));
        }
    }
}
