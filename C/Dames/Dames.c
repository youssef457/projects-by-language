#include <stdio.h>
#include <stdbool.h>

// prototypes
bool verfCol(int x, int n, char M[n][n]);
bool verfRow(int x, int n, char M[n][n]);
bool verfDeg1(int x,int y, int n, char M[n][n]);
bool verfDeg(int x,int y, int n, char M[n][n]);
void fillMat(int x, int y, int n, char M[n][n]);
void printResult(int n,char M[n][n]);

int main(){
    //Choose how many dames you want to put in
    printf("please put how many dames to put in (it must be positiv): \n");
    int DAMES;
    if (scanf("%d",&DAMES)!=1) return 1;
    // verifying for a positive number
    while(DAMES<=0){
        printf("please put how many dames to put in (it must be positiv): \n");
        if (scanf("%d",&DAMES)!=1) return 1;
    }
    char dames[DAMES][DAMES];
    // filling the matrix with . (empty)
    for(int i=0;i<DAMES;i++){
        for (int j=0;j<DAMES;j++){
            dames[i][j]='.';
        }
    }
    for(int i=0;i<DAMES;i++){
        for (int j=0;j<DAMES;j++){
            if (verfCol(j,DAMES,dames) && verfRow(i,DAMES,dames) && verfDeg1(i,j,DAMES,dames) && verfDeg(i,j,DAMES,dames)){
                printf("You can put dame in those coordinate (%d,%d) please write (Y/N) \n",i,j);
                char rep;
                if (scanf(" %c",&rep)!=1) return 1;
                if (rep=='Y'){
                    // filling the matrix with D at the chosen coordinate and fill B in the banned places
                    fillMat(i,j,DAMES,dames);
                }else{};
            }else{
                printf("we cannt put dame in this coordinate (%d,%d) bcs its banned from other dame\n",i,j);
            };
        }
    }
    printResult(DAMES,dames);
    return 0;
}

// verify column j
bool verfCol(int x, int n, char M[n][n]){
    bool verification=true;
    int i=0;
    while (verification && i<n){
        if(M[i][x]=='D'){
            verification=false;
        }else{
            i++;
        }
    }
    return verification;
}

// verify line i
bool verfRow(int x, int n, char M[n][n]){
    bool verification=true;
    int j=0;
    while (verification && j<n){
        if(M[x][j]=='D'){
            verification=false;
        }else{
            j++;
        }
    }
    return verification;
}

// verify Diagonal 1
bool verfDeg1(int x,int y, int n, char M[n][n]){
    bool verification=true;
    int i=x;
    int j=y;
    // verify from x,y to n,n
    while (verification && i<n && j<n){
        if(M[i][j]=='D'){
            verification=false;
        }else{
            i++;
            j++;
        }
    }
    // now verify from x,y to 0
    i=x;
    j=y;
    while (verification && i>=0 && j>=0){
        if(M[i][j]=='D'){
            verification=false;
        }else{
            i--;
            j--;
        }
    }
    return verification;
}

// verify Diagonal 2
bool verfDeg(int x,int y, int n, char M[n][n]){
    bool verification=true;
    int i=x;
    int j=y;
    // verify from x,y to n,0
    while (verification && i<n && j>=0){
        if(M[i][j]=='D'){
            verification=false;
        }else{
            i++;
            j--;
        }
    }
    // now verify from x,y to 0,n
    i=x;
    j=y;
    while (verification && i>=0 && j<n){
        if(M[i][j]=='D'){
            verification=false;
        }else{
            i--;
            j++;
        }
    }
    return verification;
}

void fillMat (int x, int y, int n,char M[n][n]){
    // fill column
    for(int i=0;i<n;i++){
        M[i][y]='B';
    }
    // fill line
    for(int i=0;i<n;i++){
        M[x][i]='B';
    }
    // fill Diag 1
    for(int i=x,j=y;i<n && j<n;i++,j++){
        M[i][j]='B';
    }
    for(int i=x,j=y;i>=0 && j>=0;i--,j--){
        M[i][j]='B';
    }
    // fill Diag 2
    for(int i=x,j=y;i<n && j>=0;i++,j--){
        M[i][j]='B';
    }
    for(int i=x,j=y;i>=0 && j<n;i--,j++){
        M[i][j]='B';
    }
    M[x][y]='D';
}

void printResult(int n,char M[n][n]){
    for (int i=0;i<n;i++){
        for (int j=0;j<n;j++){
            printf("dames[%d,%d]=%c ",i,j,M[i][j]);
        }
        printf("\n");
    }
}