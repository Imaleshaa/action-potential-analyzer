recording_duration = int(input("Enter the recording duration in seconds: "))
neuron_a = [0.2, 0.7, 1.2, 1.7, 2.2, 2.7, 3.2, 3.7, 4.2, 4.7]
neuron_b = [0.1, 0.2, 0.3, 1.8, 1.9, 2.0, 3.5, 3.6, 3.7, 4.9]
neuron_c = [0.3, 1.4, 2.2, 3.8, 4.6]
class SpikeTrain:
    def __init__(self, neuron, spike_times, duration):
        self.neuron = neuron
        self.spike_times = spike_times
        self.duration = duration
    def calculate_firing_rate(self):
        num_spikes = len(self.spike_times)
        firing_rate = num_spikes / self.duration
        return firing_rate
    def display_firing_rate(self):
        firing_rate = self.calculate_firing_rate()
        print(f"Firing rate of {self.neuron}: {firing_rate} spikes per second")
    def display_intervals (self):
        intervals = []
        for i in range(len(self.spike_times) - 1):
            interval = self.spike_times[i + 1] - self.spike_times[i]
            intervals.append(interval)
            rounded_intervals = [round(gap, 2) for gap in intervals]
        print(f"Intervals between spikes for {self.neuron}: {rounded_intervals} seconds")

neuron_a = SpikeTrain('Neuron A', neuron_a, recording_duration)
neuron_b = SpikeTrain('Neuron B', neuron_b, recording_duration)
neuron_c = SpikeTrain('Neuron C', neuron_c, recording_duration)


neuron_a.display_firing_rate()
neuron_b.display_firing_rate()
neuron_c.display_firing_rate()
