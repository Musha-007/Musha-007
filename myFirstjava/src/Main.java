class Human{

    // encapsulation is using the variable form the same call only
    private String name ="Musharath";

    public String getName() {
        return name;
    }
    // this keyword indicates the current object
    public void setName(String name) {
        this.name = name;
    }

    //use methods for using the private variables
    public void printing_method(Human obj1){
        System.out.println(obj1.name);
    }
}


public class Main {
    public static void main(String[] args){
        Human obj1 = new Human();
        obj1.printing_method(obj1);
        obj1.setName("Aalam");
        obj1.printing_method(obj1);

    }
}
