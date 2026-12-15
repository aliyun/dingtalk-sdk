<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListOrgOuterMembersResponseBody;

use AlibabaCloud\Tea\Model;

class items extends Model
{
    /**
     * @var string
     */
    public $createdTime;

    /**
     * @var string
     */
    public $dentryUuid;

    /**
     * @var string
     */
    public $memberId;

    /**
     * @var string
     */
    public $memberName;

    /**
     * @var string
     */
    public $memberRoleId;

    /**
     * @var string
     */
    public $memberType;

    /**
     * @var string
     */
    public $nodeName;

    /**
     * @var string
     */
    public $outsideCorpId;

    /**
     * @var string
     */
    public $updatedTime;
    protected $_name = [
        'createdTime' => 'createdTime',
        'dentryUuid' => 'dentryUuid',
        'memberId' => 'memberId',
        'memberName' => 'memberName',
        'memberRoleId' => 'memberRoleId',
        'memberType' => 'memberType',
        'nodeName' => 'nodeName',
        'outsideCorpId' => 'outsideCorpId',
        'updatedTime' => 'updatedTime',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->createdTime) {
            $res['createdTime'] = $this->createdTime;
        }
        if (null !== $this->dentryUuid) {
            $res['dentryUuid'] = $this->dentryUuid;
        }
        if (null !== $this->memberId) {
            $res['memberId'] = $this->memberId;
        }
        if (null !== $this->memberName) {
            $res['memberName'] = $this->memberName;
        }
        if (null !== $this->memberRoleId) {
            $res['memberRoleId'] = $this->memberRoleId;
        }
        if (null !== $this->memberType) {
            $res['memberType'] = $this->memberType;
        }
        if (null !== $this->nodeName) {
            $res['nodeName'] = $this->nodeName;
        }
        if (null !== $this->outsideCorpId) {
            $res['outsideCorpId'] = $this->outsideCorpId;
        }
        if (null !== $this->updatedTime) {
            $res['updatedTime'] = $this->updatedTime;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return items
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['createdTime'])) {
            $model->createdTime = $map['createdTime'];
        }
        if (isset($map['dentryUuid'])) {
            $model->dentryUuid = $map['dentryUuid'];
        }
        if (isset($map['memberId'])) {
            $model->memberId = $map['memberId'];
        }
        if (isset($map['memberName'])) {
            $model->memberName = $map['memberName'];
        }
        if (isset($map['memberRoleId'])) {
            $model->memberRoleId = $map['memberRoleId'];
        }
        if (isset($map['memberType'])) {
            $model->memberType = $map['memberType'];
        }
        if (isset($map['nodeName'])) {
            $model->nodeName = $map['nodeName'];
        }
        if (isset($map['outsideCorpId'])) {
            $model->outsideCorpId = $map['outsideCorpId'];
        }
        if (isset($map['updatedTime'])) {
            $model->updatedTime = $map['updatedTime'];
        }

        return $model;
    }
}
