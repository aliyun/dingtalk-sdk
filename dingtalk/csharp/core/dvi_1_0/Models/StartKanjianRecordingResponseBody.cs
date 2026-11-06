// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class StartKanjianRecordingResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public StartKanjianRecordingResponseBodyResult Result { get; set; }
        public class StartKanjianRecordingResponseBodyResult : TeaModel {
            /// <summary>
            /// <b>Example:</b>
            /// <para>record0001</para>
            /// </summary>
            [NameInMap("recordId")]
            [Validation(Required=false)]
            public string RecordId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>session0001</para>
            /// </summary>
            [NameInMap("sessionId")]
            [Validation(Required=false)]
            public string SessionId { get; set; }

        }

    }

}
