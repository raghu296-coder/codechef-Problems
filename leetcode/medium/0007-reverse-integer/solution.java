class Solution {
    public int reverse(int x) {
        int sum=0;
        int temp=x;
        if(x>0){

        
        while(x>0){
            int d=x%10;
            sum=sum*10+d;
            x=x/10;

        }
      
        return sum;
        }else{
             while(x<0){
            int d=x%10;
            sum=sum*10+d;
            x=x/10;
        }
        int s=(sum);
        return s;
        }
    }
}