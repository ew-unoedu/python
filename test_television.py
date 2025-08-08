# Week11_Lab12 created and submitted by Edwin Wright.
# CSCI1620-850.1255

# PYTEST library for programs with classes
import pytest
from television import *

class Test:

    def setup_method(self):
        self.remote = Television()


    def teardown_method(self):
        del self.remote

    def test_init(self):
        assert self.remote.MIN_VOLUME == 0
        assert self.remote.MAX_VOLUME == 2
        assert self.remote.MIN_CHANNEL == 0
        assert self.remote.MAX_CHANNEL == 3

    def test_power(self):
        self.remote.power()
        assert "Power = True" in self.remote.__str__()
        self.remote.power()
        assert "Power = False" in self.remote.__str__()

    def test_mute(self):
        self.remote.power()
        self.remote.volume_up()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()
        self.remote.mute()
        assert "Volume = 0" in self.remote.__str__()
        self.remote.mute()
        assert "Volume = 2" in self.remote.__str__()
        self.remote.mute()
        self.remote.volume_down()
        assert "Volume = 1" in self.remote.__str__()
        self.remote.mute()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()


    def test_channel_up(self):
        self.remote.power()
        assert "Channel = 0" in self.remote.__str__()
        self.remote.channel_up()
        assert "Channel = 1" in self.remote.__str__()
        self.remote.channel_up()
        assert "Channel = 2" in self.remote.__str__()
        self.remote.channel_up()
        assert "Channel = 3" in self.remote.__str__()
        self.remote.channel_up()
        assert "Channel = 0" in self.remote.__str__()

    def test_channel_down(self):
        self.remote.power()
        assert "Channel = 0" in self.remote.__str__()
        self.remote.channel_down()
        assert "Channel = 3" in self.remote.__str__()
        self.remote.channel_down()
        assert "Channel = 2" in self.remote.__str__()
        self.remote.channel_down()
        assert "Channel = 1" in self.remote.__str__()
        self.remote.channel_down()
        assert "Channel = 0" in self.remote.__str__()

    def test_volume_up(self):
        self.remote.power()
        assert "Volume = 0" in self.remote.__str__()
        self.remote.volume_up()
        assert "Volume = 1" in self.remote.__str__()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()

    def test_volume_down(self):
        self.remote.power()
        assert "Volume = 0" in self.remote.__str__()
        self.remote.volume_up()
        self.remote.volume_up()
        assert "Volume = 2" in self.remote.__str__()
        self.remote.volume_down()
        assert "Volume = 1" in self.remote.__str__()
        self.remote.volume_down()
        assert "Volume = 0" in self.remote.__str__()
        self.remote.volume_down()
        assert "Volume = 0" in self.remote.__str__()
        self.remote.volume_down()
        assert "Volume = 0" in self.remote.__str__()

    def test_str(self):
        self.remote.power()
        self.remote.volume_up()
        self.remote.volume_up()
        self.remote.channel_down()
        self.remote.channel_down()
        assert self.remote.__str__() == "Power = True, Channel = 2, Volume = 2"
        self.remote.volume_up()
        self.remote.mute()
        assert self.remote.__str__() == "Power = True, Channel = 2, Volume = 0"
        self.remote.power()
        assert self.remote.__str__() == "Power = True, Channel = 2, Volume = 2"
