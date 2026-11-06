// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class ListKanjianDevicesResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public ListKanjianDevicesResponseBodyResult Result { get; set; }
        public class ListKanjianDevicesResponseBodyResult : TeaModel {
            [NameInMap("hasMore")]
            [Validation(Required=false)]
            public bool? HasMore { get; set; }

            [NameInMap("items")]
            [Validation(Required=false)]
            public List<ListKanjianDevicesResponseBodyResultItems> Items { get; set; }
            public class ListKanjianDevicesResponseBodyResultItems : TeaModel {
                /// <summary>
                /// <b>Example:</b>
                /// <para>manager1234</para>
                /// </summary>
                [NameInMap("bindUserId")]
                [Validation(Required=false)]
                public string BindUserId { get; set; }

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

            }

            /// <summary>
            /// <b>Example:</b>
            /// <para>MTA</para>
            /// </summary>
            [NameInMap("nextCursor")]
            [Validation(Required=false)]
            public string NextCursor { get; set; }

        }

    }

}
