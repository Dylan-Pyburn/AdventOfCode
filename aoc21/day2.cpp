#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

vector<string> lines;
vector<string> dirs;
vector<int> vals;


void part1()
{
	int val;
	for (int i = 0; i < lines.size(); i += 2)
	{
		dirs.push_back(lines[i]);
		val = stoi(lines[i+1]);
		vals.push_back(val);
	}

	int x = 0, y = 0;
	for (int i = 0; i < dirs.size(); ++i)
	{
		if (dirs[i] == "forward")
			x += vals[i];
		else if (dirs[i] == "down")
			y += vals[i];
		else if (dirs[i] == "up")
			y -= vals[i];
	}
	
	cout << "part 1: " << x*y << endl;
}

void part2()
{
	int x = 0, y = 0, aim = 0;
	for (int i = 0; i < dirs.size(); ++i)
	{
		if (dirs[i] == "forward")
		{
			x += vals[i];
			y += vals[i] * aim;
		}
		else if (dirs[i] == "down")
			aim += vals[i];
		else if (dirs[i] == "up")
			aim -= vals[i];
	}

	cout << "part 2: " << x*y << endl;
}


void readInput(string day)
{
	ifstream infile("input"+day+".txt");
	string line;
	while (infile >> line)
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

