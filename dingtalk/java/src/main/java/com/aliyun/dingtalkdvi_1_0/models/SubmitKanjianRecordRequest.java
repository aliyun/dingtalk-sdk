// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class SubmitKanjianRecordRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>clip-001</p>
     */
    @NameInMap("bizId")
    public String bizId;

    /**
     * <p>This parameter is required.</p>
     * 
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
     * <p>1760000000000</p>
     */
    @NameInMap("startTime")
    public Long startTime;

    @NameInMap("title")
    public String title;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p><a href="https://example.com/clip.mp4">https://example.com/clip.mp4</a></p>
     */
    @NameInMap("videoUrl")
    public String videoUrl;

    public static SubmitKanjianRecordRequest build(java.util.Map<String, ?> map) throws Exception {
        SubmitKanjianRecordRequest self = new SubmitKanjianRecordRequest();
        return TeaModel.build(map, self);
    }

    public SubmitKanjianRecordRequest setBizId(String bizId) {
        this.bizId = bizId;
        return this;
    }
    public String getBizId() {
        return this.bizId;
    }

    public SubmitKanjianRecordRequest setMainTaskId(String mainTaskId) {
        this.mainTaskId = mainTaskId;
        return this;
    }
    public String getMainTaskId() {
        return this.mainTaskId;
    }

    public SubmitKanjianRecordRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public SubmitKanjianRecordRequest setStartTime(Long startTime) {
        this.startTime = startTime;
        return this;
    }
    public Long getStartTime() {
        return this.startTime;
    }

    public SubmitKanjianRecordRequest setTitle(String title) {
        this.title = title;
        return this;
    }
    public String getTitle() {
        return this.title;
    }

    public SubmitKanjianRecordRequest setVideoUrl(String videoUrl) {
        this.videoUrl = videoUrl;
        return this;
    }
    public String getVideoUrl() {
        return this.videoUrl;
    }

}
