**Second edition.** The available reference covers Steven J. Luck’s *An Introduction to the Event-Related Potential Technique* (2005, first edition). It already covers artifact correction, filtering and source localization in chapters 4, 5 and 7. I can’t verify what Luck added or expanded without the second edition’s preface and contents or the relevant chapters.

**Current amplifier.** I’d need the amplifier model, electrode type, current manufacturer’s manual and the ERP time course you want to preserve before recommending a sampling rate, filter cutoffs, gain or impedance target. The 2005 equipment specifications are historical.

The first edition does give useful checks for choosing settings (ch. 3, pp. 99–130, ch. 5, pp. 204–223, and ch. 8, pp. 317–324).

- Choose the recording bandwidth around the signal of interest. Verify that the anti-alias filter sufficiently attenuates frequencies above half the sampling rate before digitization. A nominal cutoff alone can’t establish this.
- Check the input range and resolution against a test recording. Look for clipping, noise and impedance imbalance across electrodes. Document the reference and retain the channels needed for rereferencing.
- Compare recorded event codes with physical stimulus onset over a realistic session. A photodiode for visual events or a microphone for sounds can reveal timing jitter and drift that software timestamps miss.
