# Whispers in the Wire

### Investigation and Findings

The first thing I investigated was the workstation's outbound network activity. Since the challenge mentioned that the unusual behavior had not left the network according to the firewall logs, I focused on identifying unusual external communication in the packet capture.

After inspecting the DNS traffic, I noticed two suspicious domains: `update-cdn.net` and `telemetry-sync.com`. Both contained unusually structured subdomains with long strings of seemingly random characters. This matched the first hint about suspicious-looking long subdomains.

I then inspected the DNS queries and noticed that the subdomains contained numbered prefixes, such as `01`, `02`, `03`, and so on. These prefixes suggested that the strings were fragments of a larger encoded message that needed to be reconstructed in the correct order.

### Identifying the Decoy Flag

The first suspicious domain I investigated was `telemetry-sync.com`. It contained three numbered fragments:

- `01.VTd7bjFjM190`
- `02.cnlfYnV0X24w`
- `03.fQ`

After removing the sequence numbers and combining the fragments in numerical order, I obtained:

`VTd7bjFjM190cnlfYnV0X24wfQ==`

Decoding this string using Base64 produced:

`U7{n1c3_try_but_n0}`

This looked like a flag, but it was actually a decoy. It was important not to stop at the first flag-looking result because the challenge specifically hinted at Base32 encoding.

### Discovering the Actual Exfiltration

I continued investigating `update-cdn.net`, which contained five numbered DNS subdomains:

- `01.gybqwea3i5`
- `02.wfkvtldzca`
- `03.clkzcfleal`
- `04.ysiuagycsx`
- `05.lfbucca`

I removed the numbering and concatenated the fragments in numerical order:

`gybqwea3i5wfkvtldzcaclkzcflealysiuagycsxlfbucca`

Following the second hint, I decoded the resulting string using Base32. However, the output was not immediately readable, which indicated that another decoding or transformation step was required.

### Finding the XOR Key Through HTTP Traffic

To understand the additional transformation, I inspected the HTTP traffic associated with the suspicious domain.

I found an outbound request from the workstation to `203.0.113.50`:

`GET /config HTTP/1.1`

The request used the host `update-cdn.net`. The server returned a configuration response containing the following header:

`X-Session: c4ptur3d`

The response body also contained:

`{"status":"ok","interval":30,"channel":"dns","v":"2.4.1"}`

The `channel: dns` value reinforced the suspicion that DNS was being used as the exfiltration channel. More importantly, the `X-Session` header provided the key needed for the next decoding step.

### Recovering the Real Flag

After decoding the reconstructed DNS data using Base32, I applied repeating-key XOR using the session key obtained from the HTTP response:

`c4ptur3d`

This revealed the actual stolen data and produced the final flag:

**`U7{dn5_15_n0t_ju5t_f0r_n4m35}`**

### Conclusion

The challenge demonstrated how DNS can be abused as a covert channel for data exfiltration. Instead of sending the stolen information through an obvious file upload or conventional network connection, the workstation encoded the data into DNS subdomains.

The investigation required correlating multiple protocols rather than relying on a single suspicious packet. The DNS queries contained the encoded fragments, while the HTTP configuration response provided the XOR key needed to recover the original information.

The two hints were essential: the suspicious long subdomains helped identify the DNS exfiltration activity, and the Base32 hint revealed the first decoding method. The decoy flag also served as a reminder to investigate the entire capture instead of submitting the first plausible result.

## Additional screenshots

These screenshots are included for reference while following the process described above.

![Image](image.png)

![Image2](image2.png)
