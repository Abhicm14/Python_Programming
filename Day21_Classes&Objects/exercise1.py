class Statistics:
    
    def __init__(self, data):
        self.data = sorted(data)
    
    def count(self):
        return len(self.data)
    
    def sum(self):
        return sum(self.data)
    
    def min(self):
        return min(self.data)
    
    def max(self):
        return max(self.data)
    
    def range(self):
        return self.max() - self.min()
    
    def mean(self):
        return round(self.sum() / self.count())
    
    def median(self):
        n = self.count()
        mid = n // 2
        
        if n % 2 == 0:
            return (self.data[mid - 1] + self.data[mid]) / 2
        else:
            return self.data[mid]
    
    def mode(self):
        frequency = {}
        
        for value in self.data:
            frequency[value] = frequency.get(value, 0) + 1
        
        max_freq = max(frequency.values())
        mode_value = [key for key, val in frequency.items() if val == max_freq][0]
        
        return (mode_value, max_freq)
    
    def var(self):
        mean_val = self.mean()
        squared_diffs = [(x - mean_val) ** 2 for x in self.data]
        variance = sum(squared_diffs) / self.count()
        return round(variance, 1)
    
    def std(self):
        return round(self.var() ** 0.5, 1)
    
    def freq_dist(self):
        frequency = {}
        
        for value in self.data:
            frequency[value] = frequency.get(value, 0) + 1
        
        total = self.count()
        freq_list = []
        
        for value, count in frequency.items():
            percentage = (count / total) * 100
            freq_list.append((percentage, value))
        
        freq_list.sort(key=lambda x: (-x[0], x[1]))
        
        return freq_list
    
    def describe(self):
        print(f"Count: {self.count()}")
        print(f"Sum:  {self.sum()}")
        print(f"Min:  {self.min()}")
        print(f"Max:  {self.max()}")
        print(f"Range:  {self.range()}")
        print(f"Mean:  {self.mean()}")
        print(f"Median:  {self.median()}")
        mode_val, mode_count = self.mode()
        print(f"Mode:  ({mode_val}, {mode_count})")
        print(f"Variance:  {self.var()}")
        print(f"Standard Deviation:  {self.std()}")
        print(f"Frequency Distribution: {self.freq_dist()}")


if __name__ == "__main__":
    ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
    
    data = Statistics(ages)
    
    print("=" * 60)
    print("INDIVIDUAL METHOD CALLS")
    print("=" * 60)
    print('Count:', data.count())
    print('Sum: ', data.sum())
    print('Min: ', data.min())
    print('Max: ', data.max())
    print('Range: ', data.range())
    print('Mean: ', data.mean())
    print('Median: ', data.median())
    print('Mode: ', data.mode())
    print('Standard Deviation: ', data.std())
    print('Variance: ', data.var())
    print('Frequency Distribution: ', data.freq_dist())
    
    print("\n" + "=" * 60)
    print("COMPLETE DESCRIPTION")
    print("=" * 60)
    data.describe()