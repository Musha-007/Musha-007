import jdk.dynalink.beans.StaticClass;

class Mobile{

    // Static variables
    int number;
    static String model;

    public void show_values(){
        System.out.println("this is non static number " + number + " this is the non static static string : " + model);
    }

    // Static method --> we do not even need an object to call this
    // cannot access non static variables directly into this method
    public static void showStaticvalues() {
        System.out.println(" this is the static string : " + model);
    }

    // passing the object to access non static variables
    public static void showStatic_and_NonStatic(Mobile obj1){
        System.out.println("this is non static number " + obj1.number + " this is the static string : " + model);
    }

    // Static block
    // this is called only once, irrespective of how many objects are called.

    static {
        System.out.println("this is the static block");
    }
}

public class Main {
    public static void main(String[] args){

        // Static examples
        Mobile obj1 = new Mobile();
        Mobile obj2 = new Mobile();

        obj1.number=10;
        obj2.number=12;

        // Under status variable - the changes are reflected in all the objects

        obj1.model = "phone";
        obj1.show_values();
        obj2.show_values();

        // the static variable can be access directly via class name
        // since it is going to be same for all objects across all objects.

        Mobile.model = "new phone";
        obj1.show_values();
        obj2.show_values();

        // Static method can be used directly with the class name
        Mobile.showStaticvalues();

        // pass the object to get non static values in static method
        Mobile.showStatic_and_NonStatic(obj1);


    }
}
