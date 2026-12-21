using Godot;

public partial class Player : Node
{
    // Enemy is only named in this comment
    private Health health = new Health();

    public void Hit()
    {
        health.Damage(1);
        Inventory.Add("Enemy");
    }
}
