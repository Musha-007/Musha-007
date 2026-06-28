import java.util.Arrays;

public class Main {
    public static void main(String[] args){
        System.out.println("hello world!!");
        Newclass obj = new Newclass();
        obj.justPrint();

        Array obj1 = new Array();
        //int learningArray = obj1.learningArray();
        //int multiDimensionalArray= obj1.multiDimensionalArray();
        //int jaggedarray = obj1.jaggedArray();
        ArrayStoreclassObjects obj2 = new ArrayStoreclassObjects();
        obj2.arrayStoreObjs();


    }
}

class Newclass{
    public int justPrint()
    {
        System.out.println("just printing stuff");
        return 0;
    }
}

class Array{
    public int learningArray(){
        int nums[] = {1,2,8,4};
        for (int i=0;i< nums.length;i++) {
            System.out.println(nums[i]);
        }
        return Arrays.stream(nums).sum();
    }

    public int multiDimensionalArray(){
        int masterarray[][] = new int[3][4]; // 3 is number is internal arrays and 4 is the size

        // For with arrays
        for (int i=0; i < 3; i++){
            for (int j=0; j<4; j++){
                masterarray[i][j] = (int) (Math.random()*10);
                System.out.print(masterarray[i][j]+"   ");
            }
        System.out.println();
        }

        // Enhanced for loop, to loop through the array
        for (int a []: masterarray){
            for (int b : a){
                System.out.print(b+"   ");
            }
        System.out.println();
        }
        return 0;

    }
    public int jaggedArray(){
        // jagged array
        int jaggedarray[][]= new int[3][];
        jaggedarray[0] = new int[3];
        jaggedarray[1] = new int[6];
        jaggedarray[2] = new int[12];


        for (int i=0; i< jaggedarray.length;i++){
            for (int j=0; j<jaggedarray[i].length;j++ ){
                jaggedarray[i][j] = (int) (Math.random()*10);
                System.out.print(jaggedarray[i][j]+"   ");
            }
        System.out.println();
        }
        return 0;
    }
}

class ArrayStoreclassObjects{
    int rollno;
    int marks;
    String name;
    public int arrayStoreObjs(){

        // created 3 objects with class ArrayStoreclassObjects
        ArrayStoreclassObjects s1= new ArrayStoreclassObjects();
        ArrayStoreclassObjects s2= new ArrayStoreclassObjects();
        ArrayStoreclassObjects s3= new ArrayStoreclassObjects();

        // Assign values to objects
        s1.rollno=1;
        s1.marks=99;
        s1.name="First";

        s2.rollno=2;
        s2.marks=32;
        s2.name="Second";

        s3.rollno=3;
        s3.marks=45;
        s3.name="Third";

        // created Array of "Students" with objects s1, s2, s3
        ArrayStoreclassObjects Students[] = new ArrayStoreclassObjects[3];
        Students[0]=s1;
        Students[1]=s2;
        Students[2]=s3;
        for (ArrayStoreclassObjects student : Students) {

            System.out.println(student.marks + "::" + student.name);
        }

        return 0;
    }
}