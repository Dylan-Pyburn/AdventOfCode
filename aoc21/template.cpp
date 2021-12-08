#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>

using namespace std;

vector<string> lines;


void part1()
{

}

void part2()
{

}


void readInput(string day)
{
	ifstream infile("input"+day+".txt");
	string line;
	while(getline(infile, line))
		lines.push_back(line);
}

int main(int argc, char* argv[])
{
	if (argc < 2)
	{
		cout << "provide a day" << endl;
	}
	else
	{
		readInput(argv[1]);
		part1();
		part2();
	}
}

