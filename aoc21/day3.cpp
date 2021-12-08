#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>

using namespace std;

const int NUM_BITS = 12;
int zeroes[NUM_BITS], ones[NUM_BITS];

void part1()
{
	int gamma=0, epsilon=0;
	for (int i = NUM_BITS-1; i >= 0; --i)
	{
		if (ones[i] > zeroes[i])
			gamma += pow(2, NUM_BITS - 1 - i);
		else
			epsilon += pow(2, NUM_BITS - 1 - i);
	}
	cout << "part 1: " << gamma * epsilon << endl;
}

void part2()
{

}


void readInput(string day)
{
	ifstream infile("input"+day+".txt");
	char bit;
	
	for (int i = 0; i < NUM_BITS; ++i)
		ones[i] = zeroes[i] = 0;

	int i = 0;
	while(infile >> bit)
	{
		switch (bit)
		{
			case '0': ++zeroes[i%NUM_BITS]; break;
			case '1': ++ones[i%NUM_BITS]; break;
		}
		++i;
	}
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

