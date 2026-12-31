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
            [NameInMap("executionId")]
            [Validation(Required=false)]
            public string ExecutionId { get; set; }

            [NameInMap("success")]
            [Validation(Required=false)]
            public bool? Success { get; set; }

            [NameInMap("versionNo")]
            [Validation(Required=false)]
            public string VersionNo { get; set; }

        }

    }

}
