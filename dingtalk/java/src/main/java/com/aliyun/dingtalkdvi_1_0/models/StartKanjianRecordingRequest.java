// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class StartKanjianRecordingRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>BV0000000001</p>
     */
    @NameInMap("deviceSn")
    public String deviceSn;

    /**
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("mainTaskId")
    public String mainTaskId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>manager1234</p>
     */
    @NameInMap("operatorUserId")
    public String operatorUserId;

    /**
     * <strong>example:</strong>
     * <p>morning-check</p>
     */
    @NameInMap("title")
    public String title;

    public static StartKanjianRecordingRequest build(java.util.Map<String, ?> map) throws Exception {
        StartKanjianRecordingRequest self = new StartKanjianRecordingRequest();
        return TeaModel.build(map, self);
    }

    public StartKanjianRecordingRequest setDeviceSn(String deviceSn) {
        this.deviceSn = deviceSn;
        return this;
    }
    public String getDeviceSn() {
        return this.deviceSn;
    }

    public StartKanjianRecordingRequest setMainTaskId(String mainTaskId) {
        this.mainTaskId = mainTaskId;
        return this;
    }
    public String getMainTaskId() {
        return this.mainTaskId;
    }

    public StartKanjianRecordingRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public StartKanjianRecordingRequest setTitle(String title) {
        this.title = title;
        return this;
    }
    public String getTitle() {
        return this.title;
    }

}
