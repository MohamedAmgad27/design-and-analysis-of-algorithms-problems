#include<bits/stdc++.h>
using namespace std;

class point{
    public:
    int x;
    int y;
    point(int a , int b){
        x = a;
        y = b;
    }
};

enum Colour : char {
    UNASSIGNED = '_',
    BLUE = 'B',
    GREEN = 'G',
    YELLOW = 'Y'
};
/*
TOPLEFT = [][] TOPRIGHT = [][]
          []                []    
BOTTOMLEFT = []   BOTTOMRIGHT = []
             [][]             [][]
          */
enum Format : char {
    TOPLEFT,
    TOPRIGHT,
    BOTTOMLEFT,
    BOTTOMRIGHT
};

void DisplayTiles(int grid , vector<vector<Colour>> & x){
for (size_t i = 0; i < grid; i++)
    {
     for (size_t j = 0; j < grid; j++)
     {
           switch (x[i][j]) {
                case BLUE:   cout << "\033[44m B \033[0m"; break;
                case GREEN:  cout << "\033[42m G \033[0m"; break;
                case YELLOW: cout << "\033[43m Y \033[0m"; break;
                default:     cout << " X "; break;
            }
     }
        cout<<endl;
    }
}

void PlaceTormino(Colour c , Format f , int originX , int originY , vector<vector<Colour>> & x){
    x[originX][originY] = c;
    switch (f)
    {
    case TOPLEFT:
        x[originX][originY+1] = c;
        x[originX+1][originY] = c;
        break;
    case TOPRIGHT:
        x[originX][originY-1] = c;
        x[originX+1][originY] = c;
        break;
    case BOTTOMLEFT:
        x[originX][originY+1] = c;
        x[originX-1][originY] = c;
        break;
    case BOTTOMRIGHT:
        x[originX][originY-1] = c;
        x[originX-1][originY] = c;
        break;
    default:
        break;
    }
}

//for grid 2x2 and one missing cell whose coordinates are x and y
void BaseCase (Colour c , point origin ,point missing , vector<vector<Colour>> & x){
   int originX = origin.x + (1 - (missing.x - origin.x));
    int originY = origin.y + (1 - (missing.y - origin.y));
    if (originX > missing.x)
    {
        if (originY > missing.y)
        {
            PlaceTormino(c, BOTTOMRIGHT, originX, originY, x);
        }
        else
        {
            PlaceTormino(c, BOTTOMLEFT, originX, originY, x);
        }
    }
    else
    {
        if (originY > missing.y)
        {
            PlaceTormino(c, TOPRIGHT, originX, originY, x);
        }
        else
        {
            PlaceTormino(c, TOPLEFT, originX, originY, x);
        }
    }
} 

void tileTormino(int n , Colour c , point origin , point missing , vector<vector<Colour>> & x){
    if (n == 1)
    {
        BaseCase(c, origin, missing, x);
        return;
    }
    int grid = std::pow(2,n);
    int midX = origin.x + grid/2 - 1;
    int midY = origin.y + grid/2 - 1;
    

    if (missing.x <= midX && missing.y <= midY) //blue
    {
        PlaceTormino(YELLOW, BOTTOMRIGHT, midX+1, midY+1, x);
        tileTormino(n-1, GREEN, origin, missing, x);
        tileTormino(n-1, BLUE,point(origin.x , origin.y + grid/2), point(midX , midY+1), x);
        tileTormino(n-1, BLUE, point(origin.x + grid/2 , origin.y), point(midX+1 , midY), x);
        tileTormino(n-1, GREEN,point(origin.x + grid/2 , origin.y + grid/2), point(midX+1 , midY+1), x);
    }
    else if (missing.x <= midX && missing.y > midY) //green
    {
        PlaceTormino(YELLOW, BOTTOMLEFT, midX+1, midY, x);
        tileTormino(n-1, GREEN, origin, point(midX , midY), x);
        tileTormino(n-1, BLUE, point(origin.x , origin.y + grid/2), missing, x);
        tileTormino(n-1, BLUE, point(origin.x + grid/2 , origin.y), point(midX+1 , midY), x);
        tileTormino(n-1, GREEN, point(origin.x + grid/2 , origin.y + grid/2), point(midX+1 , midY+1), x);
    }
    else if (missing.x > midX && missing.y <= midY) //blue
    {
        PlaceTormino(YELLOW, TOPRIGHT, midX, midY+1, x);
        tileTormino(n-1,GREEN, origin, point(midX , midY), x);
        tileTormino(n-1,BLUE, point(origin.x , origin.y + grid/2), point(midX , midY+1), x);
        tileTormino(n-1,BLUE, point(origin.x + grid/2 , origin.y), missing, x);
        tileTormino(n-1,GREEN, point(origin.x + grid/2 , origin.y + grid/2), point(midX+1 , midY+1), x);
    }
    else //green
    {
        PlaceTormino(YELLOW, TOPLEFT, midX, midY, x);
        tileTormino(n-1,GREEN, origin, point(midX , midY), x);
        tileTormino(n-1,BLUE, point(origin.x , origin.y + grid/2), point(midX , midY+1), x);
        tileTormino(n-1,BLUE, point(origin.x + grid/2 , origin.y), point(midX+1 , midY), x);
        tileTormino(n-1,GREEN, point(origin.x + grid/2 , origin.y + grid/2), missing, x);
    }
}
int main(){
    bool x=1 ,saved_or_manual;
    cout<<"saved tests =1 \n manual tests = 0\n";
    cin>>saved_or_manual;
    if (!saved_or_manual)
    {
        while (x)
        {
        int n = -1 , missingRow , missingColoumn; //row = x coloumn = y
        cout<<"enter N:";
        while (1)
        {
            cin>>n;
            if(n>0){break;}
            cout<<"Enter A valid N";
        }
        long grid = std::pow(2,n);
        cout<<endl<<"enter Missing Row:"; //normal indexed
        while (1)
        {
            cin>>missingRow;
            if(missingRow<=grid && missingRow>0){break;}
            cout<<"Enter A valid missingRow\n";
        }
        missingRow--;
        cout<<endl<<"enter Missing Coloumn:\n";
        while (1)
        {
            cin>>missingColoumn;
            if(missingColoumn<=grid && missingColoumn>0){break;}
            cout<<"Enter A valid missingColoumn\n";
        }
        missingColoumn--;

        vector<vector<Colour>> tiles(grid , vector<Colour>(grid,UNASSIGNED) ) ;

        tileTormino(n, BLUE ,point(0, 0), point(missingRow, missingColoumn), tiles);
        DisplayTiles(grid , tiles);
        cout<<"try again?";
        cin>>x;
        }
    }
    else
    { 
         vector<vector<Colour>> tiles(2, vector<Colour>(2, UNASSIGNED));
         tileTormino(1, YELLOW, point(0, 0), point(0, 0), tiles);
         DisplayTiles(2 , tiles);
         cout<<endl;
         tiles = vector<vector<Colour>>(4, vector<Colour>(4, UNASSIGNED));
         tileTormino(2, BLUE, point(0, 0), point(2, 1), tiles);
         DisplayTiles(4 , tiles);
         cout<<endl;
         tiles = vector<vector<Colour>>(8, vector<Colour>(8, UNASSIGNED));
         tileTormino(3, BLUE, point(0, 0), point(2, 5), tiles);
         DisplayTiles(8 , tiles);
         cout<<endl;    
         tiles = vector<vector<Colour>>(16, vector<Colour>(16, UNASSIGNED));
         tileTormino(4, BLUE, point(0, 0), point(10, 10), tiles);
         DisplayTiles(16 , tiles);
    }
    
}
