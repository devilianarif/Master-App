using UnityEngine;
using MasterApp.Game.Reference;
namespace MasterApp.Unity.Reference {
    // Optional new-project adapter. Do not replace an existing damage system.
    public sealed class IntegrityBehaviour : MonoBehaviour {
        [SerializeField, Min(1)] private int maximum = 100;
        [SerializeField] private bool repairEnabled = false;
        private Integrity model;
        private void Awake() { model = new Integrity(Mathf.Max(1, maximum)); }
        public int Current => model == null ? 0 : model.Current;
        public bool IsReady => model != null;
        public int ApplyDamage(int amount) => model == null ? 0 : model.Damage(amount);
        public int ApplyRepair(int amount) => model != null && repairEnabled ? model.Repair(amount) : 0;
    }
}
