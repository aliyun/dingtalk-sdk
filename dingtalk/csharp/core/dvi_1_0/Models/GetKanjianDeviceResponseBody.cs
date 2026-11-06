// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class GetKanjianDeviceResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public GetKanjianDeviceResponseBodyResult Result { get; set; }
        public class GetKanjianDeviceResponseBodyResult : TeaModel {
            /// <summary>
            /// <b>Example:</b>
            /// <para>80</para>
            /// </summary>
            [NameInMap("batteryLevel")]
            [Validation(Required=false)]
            public long? BatteryLevel { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>BOUND</para>
            /// </summary>
            [NameInMap("bindStatus")]
            [Validation(Required=false)]
            public string BindStatus { get; set; }

            [NameInMap("chargeStatus")]
            [Validation(Required=false)]
            public bool? ChargeStatus { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>OPEN</para>
            /// </summary>
            [NameInMap("coverStatus")]
            [Validation(Required=false)]
            public string CoverStatus { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>store-front</para>
            /// </summary>
            [NameInMap("deviceName")]
            [Validation(Required=false)]
            public string DeviceName { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>BV0000000001</para>
            /// </summary>
            [NameInMap("deviceSn")]
            [Validation(Required=false)]
            public string DeviceSn { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1.0.0</para>
            /// </summary>
            [NameInMap("firmwareVersion")]
            [Validation(Required=false)]
            public string FirmwareVersion { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>ONLINE</para>
            /// </summary>
            [NameInMap("onlineStatus")]
            [Validation(Required=false)]
            public string OnlineStatus { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1760000000000</para>
            /// </summary>
            [NameInMap("recordingStartTimeMs")]
            [Validation(Required=false)]
            public long? RecordingStartTimeMs { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>0</para>
            /// </summary>
            [NameInMap("signalStrength")]
            [Validation(Required=false)]
            public long? SignalStrength { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>32768</para>
            /// </summary>
            [NameInMap("storageFreeMb")]
            [Validation(Required=false)]
            public long? StorageFreeMb { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>65536</para>
            /// </summary>
            [NameInMap("storageTotalMb")]
            [Validation(Required=false)]
            public long? StorageTotalMb { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>IDLE</para>
            /// </summary>
            [NameInMap("workStatus")]
            [Validation(Required=false)]
            public string WorkStatus { get; set; }

        }

    }

}
