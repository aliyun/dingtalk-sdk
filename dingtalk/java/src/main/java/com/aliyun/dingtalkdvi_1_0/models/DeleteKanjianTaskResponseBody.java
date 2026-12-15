// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class DeleteKanjianTaskResponseBody extends TeaModel {
    @NameInMap("result")
    public DeleteKanjianTaskResponseBodyResult result;

    public static DeleteKanjianTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        DeleteKanjianTaskResponseBody self = new DeleteKanjianTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public DeleteKanjianTaskResponseBody setResult(DeleteKanjianTaskResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public DeleteKanjianTaskResponseBodyResult getResult() {
        return this.result;
    }

    public static class DeleteKanjianTaskResponseBodyResult extends TeaModel {
        @NameInMap("success")
        public Boolean success;

        public static DeleteKanjianTaskResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            DeleteKanjianTaskResponseBodyResult self = new DeleteKanjianTaskResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public DeleteKanjianTaskResponseBodyResult setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
