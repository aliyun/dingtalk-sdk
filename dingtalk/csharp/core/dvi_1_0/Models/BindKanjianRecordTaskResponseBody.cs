// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class BindKanjianRecordTaskResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public BindKanjianRecordTaskResponseBodyResult Result { get; set; }
        public class BindKanjianRecordTaskResponseBodyResult : TeaModel {
            [NameInMap("success")]
            [Validation(Required=false)]
            public bool? Success { get; set; }

        }

    }

}
