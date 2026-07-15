class Human{
    int age;
    String name;

    // Constructor
    // Constructor name should always be same as class name
    // No return type for constructors
    public Human(){ // Default constructor
        System.out.println("In constructor");
        age=12;
        name="Aalam";
    }
    // Constructor overloading
    public Human(int age, String name){
        this.age = age;
        this.name = name;
    }
}


public class Main {
    public static void main(String[] args){
        Human obj1 = new Human();
        Human obj2 = new Human(18,"Musharath");

    }
}
