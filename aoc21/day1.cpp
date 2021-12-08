#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

vector<string> lines;
vector<int> data;

void part1()
{
	for (auto line : lines)
		data.push_back(stoi(line));

	int counter = 0;
	for (int i = 1; i < data.size(); ++i)
		if (data[i] > data[i-1])
			++counter;

	cout << "part 1: " << counter  << endl;
}

void part2()
{
	int frame1, frame2;

	int counter = 0;
	for (int i = 1; i < data.size()-2; ++i)
	{
		frame1 = data[i-1] + data[i] + data[i+1];
		frame2 = data[i] + data[i+1] + data[i+2];
		if (frame2 > frame1)
			++counter;
	}

	cout << "part 2: " << counter << endl;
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

