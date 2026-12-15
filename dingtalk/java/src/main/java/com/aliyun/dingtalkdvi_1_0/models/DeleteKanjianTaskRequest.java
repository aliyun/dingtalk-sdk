// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class DeleteKanjianTaskRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>manager1234</p>
     */
    @NameInMap("operatorUserId")
    public String operatorUserId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("taskId")
    public String taskId;

    public static DeleteKanjianTaskRequest build(java.util.Map<String, ?> map) throws Exception {
        DeleteKanjianTaskRequest self = new DeleteKanjianTaskRequest();
        return TeaModel.build(map, self);
    }

    public DeleteKanjianTaskRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public DeleteKanjianTaskRequest setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

}
