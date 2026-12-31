// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class UpdateServiceRecordResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public UpdateServiceRecordResponseBodyResult Result { get; set; }
        public class UpdateServiceRecordResponseBodyResult : TeaModel {
            [NameInMap("recordId")]
            [Validation(Required=false)]
            public string RecordId { get; set; }

        }

    }

}
