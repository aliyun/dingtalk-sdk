// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class CreateKanjianTaskResponseBody extends TeaModel {
    @NameInMap("result")
    public CreateKanjianTaskResponseBodyResult result;

    public static CreateKanjianTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateKanjianTaskResponseBody self = new CreateKanjianTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateKanjianTaskResponseBody setResult(CreateKanjianTaskResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public CreateKanjianTaskResponseBodyResult getResult() {
        return this.result;
    }

    public static class CreateKanjianTaskResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>task0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        public static CreateKanjianTaskResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            CreateKanjianTaskResponseBodyResult self = new CreateKanjianTaskResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public CreateKanjianTaskResponseBodyResult setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

    }

}
